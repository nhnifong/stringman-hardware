"""Update the Bambu project's meshes from the exported STLs. Requires NumPy.

Rewrites print/stringman_bambu.3mf in place. Close it in Bambu Studio first, or
Studio may save its old copy over the update. Use --preview to only list changes.
"""
import argparse
import copy
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "print/stringman_bambu.3mf"
SETTINGS = "Metadata/model_settings.config"
# Alternative parts that share file names with the standard ones. The project
# holds only the standard build, so these are never used to update it.
ALTERNATIVES = "Horn mounts"
PATH = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path"


def read_stl(path):
    data = path.read_bytes()
    if len(data) < 84 or len(data) != 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
        raise ValueError(f"Expected binary STL. Check Git LFS: {path}")
    faces = np.frombuffer(data, dtype="3f4,(3,3)f4,u2", offset=84)["f1"]
    if not len(faces) or not np.isfinite(faces).all():
        raise ValueError(f"Invalid mesh: {path}")
    return faces


def triangles(mesh):
    points = re.findall(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', mesh)
    indices = re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', mesh)
    if len(indices) != mesh.count(b"<triangle ") or len(points) != mesh.count(b"<vertex "):
        raise ValueError("Unsupported mesh format")
    return np.asarray(points, dtype=float)[np.asarray(indices, dtype=int)]


def center(faces):
    return (faces.min(axis=(0, 1)) + faces.max(axis=(0, 1))) / 2


def same_mesh(old, new):
    if old.shape != new.shape:
        return False
    if np.allclose(old, new, atol=0.0001, rtol=0):
        return True
    # Compare the same triangles even when Studio reordered their vertices.
    # Match each imported point to its nearest STL vertex using a spatial index.
    vertices, ids = np.unique(new.reshape(-1, 3), axis=0, return_inverse=True)
    points, mapping = np.unique(old.reshape(-1, 3), axis=0, return_inverse=True)
    if len(points) != len(vertices):
        return False
    # Project onto a line to narrow the candidates, then check all three axes.
    direction = np.array([0.719, 0.421, 0.551])
    projection = vertices @ direction
    order = projection.argsort()
    values = projection[order]
    lower = values.searchsorted(points @ direction - 0.0002)
    upper = values.searchsorted(points @ direction + 0.0002)
    if (lower == upper).any():
        return False
    nearest = order[lower]
    for i in np.flatnonzero(upper - lower > 1):
        candidates = order[lower[i]:upper[i]]
        nearest[i] = candidates[np.abs(vertices[candidates] - points[i]).max(axis=1).argmin()]
    if np.abs(vertices[nearest] - points).max() > 0.0001:
        return False
    matched = nearest[mapping]

    def canonical(indices):
        rows = indices.reshape(-1, 3)
        start = rows.argmin(axis=1)
        rotated = rows[np.arange(len(rows))[:, None], (start[:, None] + np.arange(3)) % 3]
        return np.sort(rotated.reshape(-1, 3).view('V24').ravel())

    return np.array_equal(canonical(matched), canonical(ids))


def encode(faces):
    vertices, index = np.unique(faces.reshape(-1, 3), axis=0, return_inverse=True)
    indices = index.reshape(-1, 3)
    if (np.diff(np.sort(indices, axis=1), axis=1) == 0).any():
        raise ValueError("Degenerate triangle in replacement")
    points = ''.join('     <vertex x="%.9g" y="%.9g" z="%.9g"/>\n' % tuple(v) for v in vertices)
    tris = ''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n' % tuple(t) for t in indices)
    return f"<mesh>\n    <vertices>\n{points}    </vertices>\n    <triangles>\n{tris}    </triangles>\n   </mesh>".encode()


def refresh(project, directory, output, preview=False):
    sources = {}
    for path in directory.rglob("*.stl"):
        if ALTERNATIVES in path.relative_to(directory).parts:
            continue
        sources.setdefault(path.name, []).append(path)
    updates = {}
    checked = {}
    with ZipFile(project) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
        settings = ET.fromstring(archive.read(SETTINGS))
        objects = {obj.get("id"): obj for obj in model.findall(".//{*}resources/{*}object")}
        for obj in settings.findall("object"):
            components = objects[obj.get("id")].findall(".//{*}component")
            for part in obj.findall("part"):
                meta = {a.get("key"): a.get("value") for a in part.findall("metadata")}
                name = meta.get("source_file", "").replace("\\", "/").split("/")[-1]
                if not name.lower().endswith(".stl"):
                    continue
                if len(sources.get(name, [])) != 1:
                    raise ValueError(f"Missing or ambiguous STL: {name}")
                pid = part.get("id")
                paths = {c.get(PATH).lstrip("/") for c in components if c.get("objectid") == pid}
                filename, = paths
                key = filename, pid, name
                if key not in checked:
                    checked[key] = None
                    data = updates[filename] if filename in updates else archive.read(filename)
                    start = data.index(b'<object id="' + pid.encode() + b'"')
                    end = data.index(b'</object>', start)
                    mesh = data[data.index(b'<mesh>', start, end):data.index(b'</mesh>', start, end)+7]
                    old = triangles(mesh)
                    source = read_stl(sources[name][0]).astype(float)
                    offset = center(source) - center(old)
                    faces = source - offset
                    if same_mesh(old, faces):
                        continue
                    print("Changed:", name, filename)
                    if mesh.count(b"=") != 3 * (mesh.count(b"<vertex ") + mesh.count(b"<triangle ")):
                        raise ValueError(f"Per-face settings require manual replacement: {name}")
                    updates[filename] = data.replace(mesh, encode(faces), 1)
                    checked[key] = len(faces), offset
                if checked[key]:
                    size, offset = checked[key]
                    for axis, value in zip("xyz", offset):
                        part.find(f'metadata[@key="source_offset_{axis}"]').set("value", str(value))
                    stat = part.find("mesh_stat")
                    count = str(size)
                    stat.set("face_count", count)
            if any(c.get(PATH).lstrip("/") in updates for c in components):
                total = sum(int(p.find("mesh_stat").get("face_count")) for p in obj.findall("part"))
                obj.find("metadata[@face_count]").set("face_count", str(total))
        print(f"Checked {len(checked)} STL meshes. {len(updates)} model files changed.")
        if preview:
            print("Preview only: nothing was written.")
            return
        if not updates and not output:
            print("The project is already up to date.")
            return
        if updates:
            updates[SETTINGS] = ET.tostring(settings, encoding="utf-8", xml_declaration=True)
        target = output or project
        if output and output.exists():
            raise FileExistsError(f"Already exists: {output}")
        # Write beside the target and swap it in, so a failure leaves it intact.
        partial = target.with_name(target.name + ".partial")
        try:
            with ZipFile(partial, "w") as dest:
                for entry in archive.infolist():
                    name = entry.filename
                    dest.writestr(copy.copy(entry), updates[name] if name in updates else archive.read(entry))
            partial.replace(target)
        finally:
            partial.unlink(missing_ok=True)
        print(f"Wrote {target}. Check bed contact, orientation and clearance before slicing.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", type=Path, default=PROJECT)
    parser.add_argument("--stls", type=Path, default=ROOT / "cad/stl")
    parser.add_argument("--output", type=Path, help="Write to this new file instead of updating the project.")
    parser.add_argument("--preview", action="store_true", help="List the changes without writing anything.")
    args = parser.parse_args()
    refresh(args.project, args.stls, args.output, args.preview)
