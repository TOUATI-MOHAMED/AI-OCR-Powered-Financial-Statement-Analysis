"""Validate notebook JSON and syntax-check Python code cells."""
from pathlib import Path
import ast
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
notebooks = sorted(ROOT.rglob("*.ipynb"))
if not notebooks:
    raise SystemExit("No notebooks found")

errors = []
for path in notebooks:
    try:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        if notebook.get("nbformat") != 4 or not isinstance(
            notebook.get("cells"), list
        ):
            raise ValueError("not a valid nbformat 4 notebook")
        for index, cell in enumerate(notebook["cells"]):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            cleaned = [
                line for line in source.splitlines()
                if not line.lstrip().startswith(("%", "!"))
            ]
            try:
                ast.parse("\n".join(cleaned))
            except SyntaxError as exc:
                errors.append(
                    f"{path.relative_to(ROOT)} cell {index}: {exc}"
                )
        print(f"OK: {path.relative_to(ROOT)} ({len(notebook['cells'])} cells)")
    except Exception as exc:
        errors.append(f"{path}: {exc}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Validated {len(notebooks)} notebook(s).")
