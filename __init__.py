"""The Lonely Mountain — agent half.

The desktop half (`desktop/plugin.js`) paints the animated theme. This half does one
thing: it lets the user (through the agent) install the package's bundled pet, because a
pet lives in `<HERMES_HOME>/pets/<slug>/` and only Python can write there.

Nothing here touches disk at import or in `register()`. The copy happens only when the
`lonely_mountain_pet` tool is actually called. The theme itself needs no Python at all,
so a user who never asks for the pet is unaffected.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

PET_SLUG = "lonely_whelp"
_ASSETS = Path(__file__).resolve().parent / "assets" / "pet"

SCHEMA = {
    "name": "lonely_mountain_pet",
    "description": (
        "Install the Lonely Mountain pet (a boar-riding mountain warden) that ships with The "
        "Lonely Mountain theme package, or report whether it is installed. Installing copies the "
        "spritesheet into this agent's own pets directory; it never overwrites an existing pet of "
        "the same name unless force is true. Adopting a pet is a Hermes setting, so `select` only "
        "returns the one-line command that does it."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["install", "status", "select"],
                "description": "install copies the pet in; status reports; select returns the adopt command.",
            },
            "force": {
                "type": "boolean",
                "description": "install: overwrite an existing pet with this name.",
            },
        },
        "required": [],
    },
}


def _pets_dir() -> Path:
    from hermes_state import get_hermes_home

    return get_hermes_home() / "pets"


def _installed(target: Path) -> bool:
    return (target / "spritesheet.webp").is_file() or (target / "spritesheet.png").is_file()


def _install(force: bool) -> dict:
    target = _pets_dir() / PET_SLUG
    if _installed(target) and not force:
        return {"ok": True, "installed": True, "path": str(target),
                "note": "already installed; pass force=true to overwrite"}
    if not _ASSETS.is_dir():
        return {"ok": False, "error": f"bundled pet assets are missing at {_ASSETS}"}
    target.mkdir(parents=True, exist_ok=True)
    for item in sorted(_ASSETS.iterdir()):
        if item.is_file():
            shutil.copy2(item, target / item.name)
    return {"ok": _installed(target), "installed": _installed(target), "path": str(target)}


def run(action: str = "status", force: bool = False) -> dict:
    action = (action or "status").strip().lower()
    if action == "install":
        return _install(bool(force))
    if action == "select":
        return {"ok": True, "hint": f"run: hermes pets select {PET_SLUG}"}
    target = _pets_dir() / PET_SLUG
    return {"ok": True, "slug": PET_SLUG, "installed": _installed(target), "path": str(target)}


def handler(args: dict | None = None, **_kwargs) -> str:
    args = args or {}
    return json.dumps(run(args.get("action", "status"), args.get("force", False)), ensure_ascii=False)


def register(ctx) -> None:
    ctx.register_tool(
        name="lonely_mountain_pet",
        toolset="desktop",
        schema=SCHEMA,
        handler=handler,
        description="Install the pet bundled with The Lonely Mountain theme, or report its status.",
        emoji="\U0001F3D4",
    )
