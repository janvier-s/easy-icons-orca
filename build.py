"""Build Easy Icons here and Easy Icons Extra in the sibling repo: python3 -I build.py."""
import json
from pathlib import Path
import shutil

out = Path(__file__).resolve().parent
custom = out / "custom"
mine = json.loads((custom / "map.json").read_text())
theme = {"schemaVersion": 1}
for key in ("icons", "fileNames", "fileExtensions"):
    theme[key] = {k: f"icons/{v}.svg" for k, v in mine[key].items()}
for key, suffix in (("folderNames", ""), ("folderNamesExpanded", "_open")):
    theme[key] = {k: f"icons/folder_{v}{suffix}.svg" for k, v in mine["folderNames"].items()}

used = {p for m in theme.values() if isinstance(m, dict) for p in m.values()}
sources = {f"icons/{p.name}" for p in custom.glob("*.svg")}
if used != sources:
    raise ValueError(f"Unmatched SVGs or mappings: {sorted(used ^ sources)}")

# Orca allows 512 mappings per theme. The default keeps every design.
# All Extensions trades some exact filename overrides for extra suffixes.
variants = json.loads((out / "custom" / "variants.json").read_text())
extra = variants["extensionsOnly"]
regular = dict(theme)
for key, omitted in extra.items():
    regular[key] = {k: v for k, v in theme[key].items() if k not in omitted}
extended = dict(theme)
keep = set(variants["sharedFileNames"]) | set(extra["fileNames"])
extended["fileNames"] = {k: v for k, v in theme["fileNames"].items() if k in keep}
if {p for m in regular.values() if isinstance(m, dict) for p in m.values()} != used:
    raise ValueError("Default theme must include every icon")
extended["fileExtensions"] = {
    k: v for k, v in theme["fileExtensions"].items()
    if k not in variants["removedFromExtended"]["fileExtensions"]
}
sibling = out.parent / "53.06-easy-icons-extra-orca"
for root, content in [(out, regular), (sibling, extended)]:
    total = sum(len(m) for m in content.values() if isinstance(m, dict))
    if total > 512:
        raise ValueError(f"{root.name} exceeds Orca's mapping limit ({total}/512)")
    (root / "theme.json").write_text(json.dumps(content, indent=1) + "\n")
    shutil.rmtree(root / "icons", ignore_errors=True)
    (root / "icons").mkdir()
    paths = {p for m in content.values() if isinstance(m, dict) for p in m.values()}
    for path in sorted(paths):
        shutil.copyfile(custom / Path(path).name, root / path)
    print(root.name, total, "mappings,", len(paths), "icons")
