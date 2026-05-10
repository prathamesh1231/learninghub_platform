from django import template
import re

register = template.Library()

@register.filter
def youtube_embed(url):
    """Convert a YouTube watch URL to an embed URL."""
    if not url:
        return ''
    # Handle youtu.be/ID
    m = re.search(r'youtu\.be/([a-zA-Z0-9_-]+)', url)
    if m:
        return f'https://www.youtube.com/embed/{m.group(1)}'
    # Handle youtube.com/watch?v=ID
    m = re.search(r'[?&]v=([a-zA-Z0-9_-]+)', url)
    if m:
        return f'https://www.youtube.com/embed/{m.group(1)}'
    # Already an embed URL or other
    return url

@register.filter
def is_youtube(url):
    return url and ('youtube.com' in url or 'youtu.be' in url)
