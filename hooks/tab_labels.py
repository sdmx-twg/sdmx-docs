"""Show shorter labels in the header tabs than in the sidebar.

Material uses a section's nav title for both. The short labels are set under
`extra.tab_labels` in mkdocs.yml, keyed by the full nav title.
"""

import re
from html import escape

_TABS = re.compile(r'<nav\b[^>]*\bclass="md-tabs"[^>]*>.*?</nav>', re.DOTALL)
# Match the tab link whatever its attribute order: the PDF export plugin
# re-serialises each page before this hook runs and moves `class` before `href`.
_LABEL = re.compile(
    r'(<a\b[^>]*\bclass="md-tabs__link"[^>]*>\s*)([^<]*?)(\s*</a>)'
)


def on_post_page(output, *, page, config):
    labels = {
        escape(title): escape(short)
        for title, short in config.extra.get("tab_labels", {}).items()
    }
    if not labels:
        return output

    def shorten(match):
        label = labels.get(match.group(2), match.group(2))
        return f"{match.group(1)}{label}{match.group(3)}"

    return _TABS.sub(lambda tabs: _LABEL.sub(shorten, tabs.group(0)), output, count=1)
