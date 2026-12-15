#!/usr/bin/env python3
"""Harmonizer Semantic Lexicon CLI (zero external dependencies, Python 3.11+).

Commands:
  python -B tools/lexicon.py brief          # Dense inbound seat scale-up card
  python -B tools/lexicon.py lookup <term>  # Exact or alias lookup (--json optional)
  python -B tools/lexicon.py render         # Deterministically generate LEXICON.md
  python -B tools/lexicon.py check          # Validate schema, uniqueness, hygiene, and LEXICON.md parity
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "lexicon.json"
DEFAULT_MARKDOWN = ROOT / "LEXICON.md"

REQUIRED_TOP = ("schema_version", "name", "version", "description", "scale_up", "groups", "terms")
REQUIRED_GROUP = ("id", "title", "summary")
REQUIRED_TERM = ("id", "term", "aliases", "group", "definition", "why", "not_this", "enforced_by")

FORBIDDEN_PUBLIC_TOKENS = (
    "c:\\users\\",
    "c:/users/",
    "c:\\mira",
    "c:/mira",
    "colinize",
    "local_private",
    "dir-c",
)


def load_lexicon(path: Path = DEFAULT_SOURCE) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _norm(token: str) -> str:
    return re.sub(r"[\s_-]+", "_", token.strip().lower())


def validate_lexicon(data: dict[str, Any], raw_text: str | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Lexicon root must be a JSON object"]

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"Missing top-level field: {key}")
    if data.get("schema_version") != "harmonizer.lexicon.v1":
        errors.append(f"Unexpected schema_version: {data.get('schema_version')!r}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(data.get("version", ""))):
        errors.append(f"Invalid semver version: {data.get('version')!r}")

    scale_up = data.get("scale_up")
    if not isinstance(scale_up, dict) or not str(scale_up.get("purpose", "")).strip():
        errors.append("scale_up.purpose must be a nonempty string")
    boot = scale_up.get("boot_sequence") if isinstance(scale_up, dict) else None
    if not isinstance(boot, list) or len(boot) < 3 or any(not isinstance(x, str) or not x.strip() for x in boot):
        errors.append("scale_up.boot_sequence must be a list of at least 3 nonempty strings")

    groups = data.get("groups")
    group_ids: set[str] = set()
    if not isinstance(groups, list) or not groups:
        errors.append("groups must be a nonempty list")
    else:
        for i, grp in enumerate(groups):
            if not isinstance(grp, dict):
                errors.append(f"groups[{i}] must be an object")
                continue
            for k in REQUIRED_GROUP:
                if not isinstance(grp.get(k), str) or not grp[k].strip():
                    errors.append(f"groups[{i}].{k} must be a nonempty string")
            gid = grp.get("id", "")
            if not re.fullmatch(r"[a-z][a-z0-9_]*", gid):
                errors.append(f"Invalid group id: {gid!r}")
            elif gid in group_ids:
                errors.append(f"Duplicate group id: {gid!r}")
            else:
                group_ids.add(gid)

    terms = data.get("terms")
    seen_ids: set[str] = set()
    seen_keys: dict[str, str] = {}
    if not isinstance(terms, list) or not terms:
        errors.append("terms must be a nonempty list")
    else:
        for i, entry in enumerate(terms):
            if not isinstance(entry, dict):
                errors.append(f"terms[{i}] must be an object")
                continue
            for k in REQUIRED_TERM:
                if k == "aliases":
                    aliases = entry.get("aliases")
                    if not isinstance(aliases, list) or any(not isinstance(a, str) or not a.strip() for a in aliases):
                        errors.append(f"terms[{i}].aliases must be a list of nonempty strings")
                elif not isinstance(entry.get(k), str) or not entry[k].strip():
                    errors.append(f"terms[{i}].{k} must be a nonempty string")
            tid = entry.get("id", "")
            if not re.fullmatch(r"[a-z][a-z0-9_]*", tid):
                errors.append(f"Invalid term id: {tid!r}")
            elif tid in seen_ids:
                errors.append(f"Duplicate term id: {tid!r}")
            else:
                seen_ids.add(tid)

            if entry.get("group") not in group_ids:
                errors.append(f"Term {tid!r} references unknown group {entry.get('group')!r}")

            for raw_key in [tid, entry.get("term", ""), *(entry.get("aliases") or [])]:
                if not isinstance(raw_key, str) or not raw_key.strip():
                    continue
                nk = _norm(raw_key)
                prev = seen_keys.get(nk)
                if prev is not None and prev != tid:
                    errors.append(f"Lookup key collision {raw_key!r} (normalized {nk!r}) between {prev!r} and {tid!r}")
                else:
                    seen_keys[nk] = tid

    blob = raw_text if raw_text is not None else json.dumps(data, ensure_ascii=False)
    low = blob.lower().replace("\\\\", "\\").replace("\\", "/")
    for token in FORBIDDEN_PUBLIC_TOKENS:
        norm_token = token.replace("\\", "/")
        if norm_token in low:
            errors.append(f"Forbidden private/local token found in public lexicon: {token!r}")

    return errors


def render_markdown(data: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# {data['name']} (`v{data['version']}`)",
        "",
        "<!-- Generated deterministically from lexicon.json by tools/lexicon.py render. Do not edit by hand. -->",
        "",
        data["description"],
        "",
        "## Inbound Seat Scale-Up (Dense Boot)",
        "",
        data["scale_up"]["purpose"],
        "",
    ]
    for idx, step in enumerate(data["scale_up"]["boot_sequence"], 1):
        lines.append(f"{idx}. {step}")

    lines.extend(["", "## Quick Reference Table", "", "| Term | Operational Definition | Not This |", "|---|---|---|"])
    for entry in data["terms"]:
        aliases = f" (`{'`, `'.join(entry['aliases'][:2])}`)" if entry["aliases"] else ""
        lines.append(
            f"| **{entry['term']}**{aliases} | {entry['definition']} | {entry['not_this']} |"
        )

    by_group: dict[str, list[dict[str, Any]]] = {}
    for entry in data["terms"]:
        by_group.setdefault(entry["group"], []).append(entry)

    for grp in data["groups"]:
        lines.extend(["", f"## {grp['title']}", "", grp["summary"], ""])
        for entry in by_group.get(grp["id"], []):
            alias_str = ", ".join(f"`{a}`" for a in entry["aliases"]) if entry["aliases"] else "none"
            lines.extend([
                f"### `{entry['id']}` — {entry['term']}",
                f"- **Definition:** {entry['definition']}",
                f"- **Why:** {entry['why']}",
                f"- **Not this:** {entry['not_this']}",
                f"- **Enforced by:** {entry['enforced_by']}",
                f"- **Aliases:** {alias_str}",
                "",
            ])

    return "\n".join(lines).rstrip() + "\n"


def _terse_clause(text: str, max_len: int = 76) -> str:
    """Return the first compact clause of a definition, cleanly capped to max_len."""
    clean = " ".join(text.strip().split())
    if len(clean) <= max_len:
        return clean
    first = re.split(r"(?<=[.;])\s+", clean, maxsplit=1)[0]
    if len(first) <= max_len:
        return first
    trimmed = clean[: max_len - 3].rsplit(" ", 1)[0].rstrip(",;:")
    return (trimmed or clean[: max_len - 3]) + "..."


def render_brief_terse(data: dict[str, Any]) -> str:
    """Ultra-compact (~2 KB) cold-boot lexicon card (1 line per term)."""
    lines = [
        f"HARMONIZER LEXICON v{data['version']} (TERSE BOOT CARD)",
        "BOOT: pickup --packet -> start -> [freeze] -> verify -> [thaw] -> stop",
    ]
    for entry in data["terms"]:
        lines.append(f"  {entry['id']}: {_terse_clause(entry['definition'])}")
    lines.append("Use 'lexicon.py lookup <term>' or 'lexicon.py brief' for full anti-definitions.")
    return "\n".join(lines) + "\n"


def render_brief(data: dict[str, Any]) -> str:
    lines = [
        f"HARMONIZER LEXICON v{data['version']} — INBOUND SEAT SCALE-UP CARD",
        "=" * 64,
        data["scale_up"]["purpose"],
        "",
        "BOOT SEQUENCE:",
    ]
    for idx, step in enumerate(data["scale_up"]["boot_sequence"], 1):
        lines.append(f"  {idx}. {step}")
    lines.append("")
    lines.append("TIGHT VOCABULARY (term = exact meaning | != common misreading):")
    for entry in data["terms"]:
        lines.append(f"  - {entry['id']}: {entry['definition']} [!= {entry['not_this']}]")
    return "\n".join(lines) + "\n"


def lookup_term(data: dict[str, Any], query: str) -> dict[str, Any] | None:
    target = _norm(query)
    for entry in data["terms"]:
        candidates = [entry["id"], entry["term"], *entry["aliases"]]
        if any(_norm(c) == target for c in candidates):
            return entry
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE, help="Path to lexicon.json")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_brief = sub.add_parser("brief", help="Print the dense inbound seat scale-up card")
    p_brief.add_argument(
        "--terse",
        action="store_true",
        help="Print ultra-compact (~2 KB) 1-line-per-term cold-boot card",
    )

    p_lookup = sub.add_parser("lookup", help="Look up one term by id, display name, or alias")
    p_lookup.add_argument("query", help="Term id, name, or alias (e.g. kappa, delta, seat, freeze)")
    p_lookup.add_argument("--json", action="store_true", help="Output matching entry as JSON")

    p_render = sub.add_parser("render", help="Render LEXICON.md deterministically from lexicon.json")
    p_render.add_argument("--out", type=Path, default=DEFAULT_MARKDOWN, help="Output Markdown path")

    p_check = sub.add_parser("check", help="Validate lexicon.json and verify LEXICON.md parity")
    p_check.add_argument("--markdown", type=Path, default=DEFAULT_MARKDOWN, help="Rendered LEXICON.md path")

    args = parser.parse_args(argv)
    raw = args.source.read_text(encoding="utf-8")
    data = json.loads(raw)

    if args.cmd == "brief":
        sys.stdout.write(render_brief_terse(data) if args.terse else render_brief(data))
        return 0

    if args.cmd == "lookup":
        match = lookup_term(data, args.query)
        if match is None:
            print(f"Unknown term: {args.query!r}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(match, ensure_ascii=False, indent=2))
        else:
            print(f"{match['term']} (`{match['id']}` · group: {match['group']})")
            print(f"  Definition : {match['definition']}")
            print(f"  Why        : {match['why']}")
            print(f"  Not this   : {match['not_this']}")
            print(f"  Enforced by: {match['enforced_by']}")
            if match["aliases"]:
                print(f"  Aliases    : {', '.join(match['aliases'])}")
        return 0

    if args.cmd == "render":
        errors = validate_lexicon(data, raw)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        rendered = render_markdown(data)
        args.out.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"Rendered {len(data['terms'])} terms to {args.out}")
        return 0

    if args.cmd == "check":
        errors = validate_lexicon(data, raw)
        if not args.markdown.is_file():
            errors.append(f"Missing rendered markdown file: {args.markdown}")
        else:
            expected = render_markdown(data)
            actual = args.markdown.read_text(encoding="utf-8").replace("\r\n", "\n")
            if actual != expected:
                errors.append(
                    f"{args.markdown.name} is out of sync with {args.source.name}. "
                    "Run `python -B tools/lexicon.py render`."
                )
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(f"OK: {len(data['terms'])} terms across {len(data['groups'])} groups validated; {args.markdown.name} in sync.")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
