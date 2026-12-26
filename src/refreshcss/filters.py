from django.core.cache import cache

from refreshcss.html.site import DjangoSite
from refreshcss.main import RefreshCSS

REFRESH_CSS_SITE_CACHE_KEY = "refreshcss:site"


def clean(css_text: str) -> str:
    site = cache.get(REFRESH_CSS_SITE_CACHE_KEY)

    if not site:
        site = DjangoSite()
        site.parse()

        cache.set(REFRESH_CSS_SITE_CACHE_KEY, site)

    return RefreshCSS(site=site).clean(css_text)


class RefreshCSSFilter:
    """Filter for `dj-cinch` and `django-compressor`.

    It has the same methods as their `FilterBase`, but does not inherit from it so that neither library is required.
    """

    run_with_compression_disabled = False

    def __init__(self, content: str, **kwargs):  # noqa: ARG002
        self.content = content

    def input(self, **kwargs) -> str:
        """Called for each file. Only the combined CSS is cleaned, so tell the library to skip this."""

        raise NotImplementedError

    def output(self, **kwargs) -> str:  # noqa: ARG002
        """Called for the combined CSS."""

        return clean(self.content)
