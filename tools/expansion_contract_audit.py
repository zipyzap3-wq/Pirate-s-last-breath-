#!/usr/bin/env python3
"""Cross-pack audit for fruit Creative visibility, item textures and components."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path


def strip_jsonc(source):
    out, i, quote, escaped = [], 0, None, False
    while i < len(source):
        c = source[i]
        n = source[i + 1] if i + 1 < len(source) else ""
        if quote:
            out.append(c)
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == quote:
                quote = None
            i += 1
        elif c in ('"', "'"):
            quote = c
            out.append(c)
            i += 1
        elif c == "/" and n == "/":
            i += 2
            while i < len(source) and source[i] not in "\r\n":
                i += 1
        elif c == "/" and n == "*":
            i += 2
            while i + 1 < len(source) and source[i:i+2] != "*/":
                i += 1
            i = min(len(source), i + 2)
        else:
            out.append(c)
            i += 1
    source = "".join(out)
    out, i, quote, escaped = [], 0, None, False
    while i < len(source):
        c = source[i]
        if quote:
            out.append(c)
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == quote:
                quote = None
            i += 1
        elif c in ('"', "'"):
            quote = c
            out.append(c)
            i += 1
        elif c == ",":
            j = i + 1
            while j < len(source) and source[j].isspace():
                j += 1
            if j < len(source) and source[j] in "}]":
                i += 1
            else:
                out.append(c)
                i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out)


def read_json(path):
    return json.loads(strip_jsonc(path.read_text(encoding="utf-8-sig")))


def run_audit(bp, rp):
    report = {"summary": {}, "issues": []}

    def add(severity, code, path, message):
        report["issues"].append({
            "severity": severity, "code": code,
            "path": str(path), "message": message
        })

    item_files = sorted((bp / "items").rglob("*.json")) if (bp / "items").exists() else []
    identifiers, icon_keys, component_refs = {}, set(), set()
    fruit_count = 0

    for path in item_files:
        rel = path.relative_to(bp).as_posix()
        try:
            data = read_json(path)
        except Exception as exc:
            add("error", "ITEM_JSON_INVALID", rel, str(exc))
            continue
        item = data.get("minecraft:item", {})
        description = item.get("description", {})
        identifier = description.get("identifier")
        if not isinstance(identifier, str) or ":" not in identifier:
            add("error", "ITEM_IDENTIFIER_INVALID", rel, "Missing or unnamespaced item identifier.")
        elif identifier in identifiers:
            add("error", "ITEM_IDENTIFIER_DUPLICATE", rel, f"Also defined in {identifiers[identifier]}.")
        else:
            identifiers[identifier] = rel

        if rel.startswith("items/00akumanomi/"):
            fruit_count += 1
            category = description.get("menu_category", {}).get("category")
            if category != "items":
                add("error", "FRUIT_CREATIVE_CATEGORY", rel,
                    f"Fruit item must explicitly use category='items'; found {category!r}.")

        components = item.get("components", {})
        icon = components.get("minecraft:icon")
        icon_key = icon if isinstance(icon, str) else icon.get("texture") if isinstance(icon, dict) else None
        if icon_key:
            icon_keys.add(icon_key)
        else:
            add("warning", "ITEM_ICON_MISSING", rel, "No minecraft:icon texture key found.")

        custom = components.get("minecraft:custom_components", [])
        if isinstance(custom, str):
            component_refs.add(custom)
        elif isinstance(custom, list):
            component_refs.update(x for x in custom if isinstance(x, str))

    atlas_path = rp / "textures" / "item_texture.json"
    atlas = {}
    if not atlas_path.exists():
        add("error", "ITEM_ATLAS_MISSING", "textures/item_texture.json", "Resource Pack item atlas is missing.")
    else:
        try:
            atlas = read_json(atlas_path).get("texture_data", {})
            if not isinstance(atlas, dict):
                raise ValueError("texture_data must be an object")
        except Exception as exc:
            add("error", "ITEM_ATLAS_INVALID", "textures/item_texture.json", str(exc))
            atlas = {}

    for key in sorted(icon_keys):
        if key not in atlas:
            add("error", "ITEM_ICON_UNMAPPED", "textures/item_texture.json", f"Icon key {key!r} is not mapped.")
            continue
        entry = atlas[key]
        texture = entry.get("textures") if isinstance(entry, dict) else None
        if isinstance(texture, str):
            texture = texture if texture.endswith(".png") else texture + ".png"
        elif isinstance(texture, list) and texture and isinstance(texture[0], str):
            texture = texture[0] if texture[0].endswith(".png") else texture[0] + ".png"
        else:
            texture = None
        if texture and not (rp / texture.replace("\\", "/").lstrip("/")).is_file():
            add("error", "ITEM_TEXTURE_FILE_MISSING", "textures/item_texture.json",
                f"{key!r} points to missing texture {texture!r}.")

    registered = set()
    rx = re.compile(r"""registerCustomComponent\s*\(\s*["']([^"']+)["']""")
    scripts = bp / "scripts"
    if scripts.exists():
        for path in scripts.rglob("*.js"):
            registered.update(rx.findall(path.read_text(encoding="utf-8-sig", errors="replace")))
    for component in sorted(component_refs - registered):
        add("error", "CUSTOM_COMPONENT_UNREGISTERED", "scripts/",
            f"Item references {component!r}, but no registration was found.")
    for component in sorted(registered - component_refs):
        add("warning", "CUSTOM_COMPONENT_UNUSED", "scripts/",
            f"Registered component {component!r} is not referenced by an item.")

    counts = Counter(x["severity"] for x in report["issues"])
    report["summary"] = {
        "item_files": len(item_files),
        "unique_item_identifiers": len(identifiers),
        "fruit_item_files": fruit_count,
        "icon_keys_referenced": len(icon_keys),
        "custom_components_referenced": len(component_refs),
        "custom_components_registered": len(registered),
        "errors": counts.get("error", 0),
        "warnings": counts.get("warning", 0),
    }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--behavior-pack", required=True, type=Path)
    parser.add_argument("--resource-pack", required=True, type=Path)
    parser.add_argument("--report", type=Path, default=Path("build/expansion-contract-report.json"))
    args = parser.parse_args()
    report = run_audit(args.behavior_pack.resolve(), args.resource_pack.resolve())
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2))
    for item in report["issues"]:
        print(f'{item["severity"].upper():7} {item["code"]}: {item["path"]}: {item["message"]}')
    return 1 if report["summary"]["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
