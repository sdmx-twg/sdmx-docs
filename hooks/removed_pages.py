"""Leave out pages that a component ships but this site does not publish.

A component's pages and nav live in its submodule, so they cannot be dropped
from this repository directly. The pages to leave out are listed under
`extra.removed_pages` in mkdocs.yml, as paths within a component's docs folder.
"""

from mkdocs.plugins import event_priority


def _is_removed(path, removed):
    return any(path == page or path.endswith(f"/{page}") for page in removed)


def _prune(nav, removed):
    pruned = []
    for item in nav:
        value = next(iter(item.values())) if isinstance(item, dict) else item
        if isinstance(value, list):
            item = {next(iter(item)): _prune(value, removed)}
        elif isinstance(value, str) and _is_removed(value, removed):
            continue
        pruned.append(item)
    return pruned


# Run after the monorepo plugin has merged the components' nav files.
@event_priority(-100)
def on_config(config):
    removed = config.extra.get("removed_pages", [])
    if removed and config.nav:
        config.nav = _prune(config.nav, removed)
    return config


def on_files(files, *, config):
    removed = config.extra.get("removed_pages", [])
    for file in list(files):
        if _is_removed(file.src_uri, removed):
            files.remove(file)
    return files
