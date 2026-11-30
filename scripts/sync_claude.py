"""Render Claude Code skills and agents from the shared Markdown and routing tables."""

from __future__ import annotations

import argparse
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / ".agents"
CLAUDE = ROOT / ".claude"
GENERATED = "<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->"


def render_files() -> dict[Path, str | Path]:
    routes = tomllib.loads((SHARED / "routing.toml").read_text())
    adapter = tomllib.loads((CLAUDE / "routing.toml").read_text())
    outputs: dict[Path, str | Path] = {}
    for group, pattern in (("skills", "*/SKILL.md"), ("roles", "*.md")):
        for source in sorted((SHARED / group).glob(pattern)):
            is_role = group == "roles"
            name = source.stem if is_role else source.parent.name
            route = routes[group].pop(name)
            model = adapter["models"][route["model_class"]]
            effort = route["effort"]
            if effort not in {"low", "medium", "high"}:
                raise ValueError(f"Invalid effort for {name}: {effort}")
            prefix, header, body = source.read_text().split("---\n", 2)
            if prefix or f"name: {name}" not in header.splitlines():
                raise ValueError(f"Invalid frontmatter in {source}")
            native = f"model: {model}\neffort: {effort}\n"
            if is_role:
                native += f"tools: {adapter['tools'].pop(name)}\n"
                target = CLAUDE / "agents" / source.name
            else:
                target = CLAUDE / "skills" / name / "SKILL.md"
                for resource in source.parent.iterdir():
                    if resource != source:
                        outputs[target.parent / resource.name] = resource.relative_to(
                            target.parent, walk_up=True
                        )
            outputs[target] = f"---\n{header}{native}---\n\n{GENERATED}\n{body}"
        if routes[group]:
            raise ValueError(
                f"Routing entries without {group}: {sorted(routes[group])}"
            )
    if adapter["tools"]:
        raise ValueError(f"Tool lists without roles: {sorted(adapter['tools'])}")
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="List outdated files without writing"
    )
    args = parser.parse_args()
    try:
        outputs = render_files()
    except (KeyError, ValueError, OSError) as error:
        print(f"Invalid agent configuration: {error}", file=sys.stderr)
        return 1
    stale = []
    for target, contents in outputs.items():
        if isinstance(contents, Path):
            if target.is_symlink() and target.readlink() == contents:
                continue
            if args.check or target.is_symlink() or target.exists():
                stale.append(target)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.symlink_to(contents)
            continue
        if target.is_file() and target.read_text() == contents:
            continue
        if args.check:
            stale.append(target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(contents)
    candidates = [
        *(CLAUDE / "agents").glob("*.md"),
        *(CLAUDE / "skills").glob("*/SKILL.md"),
    ]
    for path in candidates:
        if path not in outputs and GENERATED in path.read_text():
            stale.append(path)
    for path in stale:
        print(f"Outdated adapter: {path.relative_to(ROOT)}", file=sys.stderr)
    return int(bool(stale))


if __name__ == "__main__":
    raise SystemExit(main())
