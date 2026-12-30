import re
from html import unescape

from django.core.exceptions import ValidationError

_LINK = re.compile(r'(<a (?:[a-z-]+="[^"]*" )*href=")([^"]*)')
_COMPLETE_URL = re.compile(r"https?://|mailto:|tel:|[/#?]", re.IGNORECASE)
_EMAIL = re.compile(r"[^\s@/]+@[^\s@/]+\.[^\s@/]+")
_WEB_ADDRESS = re.compile(r"[^\s/?#@:]+\.[^\s/?#@:.]{2,}(:\d+)?([/?#]\S*)?")


def complete_links(html: str) -> str:
    """Add the missing https:// or mailto: to the links of sanitized HTML."""
    return _LINK.sub(lambda match: match[1] + _complete_url(match[2].strip()), html)


def _complete_url(url: str) -> str:
    if _COMPLETE_URL.match(url):
        return url
    if _EMAIL.fullmatch(url):
        return f"mailto:{url}"
    if _WEB_ADDRESS.fullmatch(url):
        return f"https://{url}"
    raise ValidationError(
        'The link "%(url)s" is not valid. Use a full address, such as '
        "https://example.com, or start it with / to link to a page of this site.",
        code="invalid_link",
        params={"url": unescape(url)},
    )
