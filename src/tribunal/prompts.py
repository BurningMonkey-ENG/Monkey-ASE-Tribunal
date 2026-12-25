"""Load persona, format and case files from the prompts/ folder."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parents[2] / "prompts"


@dataclass
class Persona:
    id: str
    role: str
    body: str
    meta: dict[str, str] = field(default_factory=dict)


def parse_persona(text: str) -> tuple[dict[str, str], str]:
    """Split a persona file into its metadata block and its prompt body."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text.strip()
    meta: dict[str, str] = {}
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return meta, "\n".join(lines[i + 1 :]).strip()
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    raise ValueError("Persona metadata block is not closed with ---")


def load_persona(path: Path) -> Persona:
    meta, body = parse_persona(path.read_text(encoding="utf-8"))
    return Persona(id=meta.get("id", path.stem), role=meta.get("role", ""), body=body, meta=meta)


def load_personas(kind: str, prompts_dir: Path = PROMPTS_DIR) -> list[Persona]:
    """Load every persona of one kind: 'advocates' or 'judges'."""
    folder = prompts_dir / "personas" / kind
    return [load_persona(p) for p in sorted(folder.glob("*.md"))]
