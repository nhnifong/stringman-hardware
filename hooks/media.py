import os
import re
from mkdocs.utils import log, get_relative_url

# We use an environment variable to determine if we should replace URLs.
# In Cloud Build, this will be set to the inactive bucket URL.
# Locally, it will be unset, so you can still view docs relative to the repo.
ASSET_BUCKET_URL = os.environ.get('ASSET_BUCKET_URL')

VIDEO_PATTERN = re.compile(r"!\[[^\]]*\]\((?P<path>[^)\s]+\.(?:mp4|webm))\)(?:\{(?P<attrs>[^}]*)\})?")

def embed_videos(markdown, page):
    """
    Turns ![](images/foo.mp4){ width=45% } into an inline <video> tag that
    plays like a gif. Raw HTML src attributes aren't rewritten by mkdocs, so
    resolve the path here (to the bucket if configured, else relative to the page).
    """
    def replace_video(match):
        path = match.group('path').lstrip('/')
        if ASSET_BUCKET_URL and path.startswith(('assets', 'images')):
            src = f"{ASSET_BUCKET_URL}/docs/{path}"
        elif '://' in path:
            src = path
        else:
            src = get_relative_url(path, page.url)
        width = re.search(r"width=(\S+)", match.group('attrs') or '')
        style = f' style="width:{width.group(1)}"' if width else ''
        return f'<video src="{src}"{style} autoplay loop muted playsinline controls preload="metadata"></video>'

    return VIDEO_PATTERN.sub(replace_video, markdown)

def on_page_markdown(markdown, page, config, files):
    markdown = embed_videos(markdown, page)
    return replace_asset_urls(markdown)

def replace_asset_urls(markdown):
    """
    Prepends the Asset Bucket URL to markdown images and links if the 
    ASSET_BUCKET_URL environment variable is present.
    """
    if not ASSET_BUCKET_URL:
        # Silently return if no bucket is configured (Standard local behavior)
        return markdown

    # This regex looks for Markdown image or link patterns starting with assets/ or images/
    # Pattern: [text](assets/...) or ![text](images/...)
    pattern = re.compile(r"(!?\[.*\]\()(?P<path>(?:assets|images).+?)(\)(?:\{.*\})?)")

    def replace_url(match):
        original_path = match.group('path')
        # Ensure we don't have double slashes if the path starts with /
        clean_path = original_path.lstrip('/')
        
        # We append /docs/ to match where sync-assets puts them in GCS
        new_url = f"{ASSET_BUCKET_URL}/docs/{clean_path}"
        
        log.info(f"URL Replacer: {original_path} -> {new_url}")
        return f"{match.group(1)}{new_url}{match.group(3)}"

    return pattern.sub(replace_url, markdown)