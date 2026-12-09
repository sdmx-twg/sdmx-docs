"""Point the semver guidelines' links to a folder at the folder's first page.

The semver README links to a folder, which GitHub shows as a file listing.
MkDocs has no page for a folder, so it warns and the strict build fails.
"""

import re
from pathlib import Path
from urllib.parse import quote, unquote

_FOLDER_LINK = re.compile(r"\]\((?!\w+:|/|#)([^)\s#]*/)\)")


def on_page_markdown(markdown, *, page, config, files):
    if not page.file.src_uri.startswith("semver/"):
        return markdown

    source_dir = Path(page.file.abs_src_path).parent

    def first_page(match):
        folder = source_dir / unquote(match.group(1))
        pages = sorted(folder.glob("*.md"), key=lambda path: path.name.lower())
        if not pages:
            return match.group(0)
        return f"]({match.group(1)}{quote(pages[0].name)})"

    return _FOLDER_LINK.sub(first_page, markdown)
