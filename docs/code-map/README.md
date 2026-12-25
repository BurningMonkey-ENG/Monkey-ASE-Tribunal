# Code map

A one-page map of this repository: what each file and function does, why it exists, what to watch out for, and what uses what.

**To read it,** download or clone the repository and open `index.html` in a browser. It works offline. GitHub shows the page's source, not the page.

## Files

| File | Contents |
|---|---|
| `index.html` | The map. Generated, so do not edit it. |
| `data.json` | The groups, the items and the lines between them |
| `notes.json` | The description of each item, written by hand |
| `template.html` | The page design |
| `assemble.py` | Checks the map and writes `index.html` |
| `LICENSE-viewer.txt` | License of the viewer that the page design is based on |

## Updating it

Do this in the same pull request as the code change.

1. If you added, removed or renamed a file or function, or changed what calls what, edit `data.json`.
2. Read what you changed from start to end, then update its entry in `notes.json`. If a file marked "Not used by the code yet" is now used, remove its `status`. Never write a note from the name alone.
3. Run `python docs/code-map/assemble.py`. It stops if an item has no notes, a file is gone, or a source, test or prompt file is missing from the map. It cannot tell whether a note is still true.

## Where the lines come from

- `contains`, `calls`, `imports` and `references` come from the Python syntax tree, read with [graphify](https://pypi.org/project/graphifyy/).
- `reads` was recorded by watching which files `load_personas` opened.

Do not add a line because it seems likely. If the code does not make the connection yet, leave the item unconnected.
