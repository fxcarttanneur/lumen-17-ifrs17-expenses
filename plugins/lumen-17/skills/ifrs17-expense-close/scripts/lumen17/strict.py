"""Strict mode: no AI takes part in the close.

Switched on by ``"no_ai": true`` in ``policy.json`` or by ``LUMEN_NO_AI=1`` in the environment. Either is enough, and
neither can be overruled by an option. Every step that would call an AI then stops with an error. It never falls back
in silence, so nobody can believe that an AI was used, or was not, when the opposite is true.

The steps also stop when an AI assistant starts them. The launcher of an assistant skill says so, a tool server can set
``LUMEN_ASSISTANT=1``, and Claude Code sets ``CLAUDECODE``. Other assistants cannot be recognised, and nothing here can
stop a person from opening a result in one. That needs the insurer's own rules on its machines.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

VARIABLE, KEY = "LUMEN_NO_AI", "no_ai"
ASSISTANT = ("LUMEN_ASSISTANT", "CLAUDECODE")
_OFF = {"", "0", "false", "no", "off"}


class AIBlocked(SystemExit):
    """Ends the command with exit code 1. Not an ``Exception``, so no "AI unavailable" handler can swallow it."""


_started_by_assistant = False


def _set(name: str) -> bool:
    return os.getenv(name, "").strip().lower() not in _OFF


def from_assistant() -> None:
    """The launcher of an assistant skill says that an assistant started it."""
    global _started_by_assistant
    _started_by_assistant = True


def in_files(*folders: Path | str | None) -> bool:
    """Is strict mode on in the set-up of these folders? They are the inputs or a closed pack."""
    for folder in filter(None, folders):
        for name in ("policy.json", "run_manifest.json", "audit_pack.json"):
            try:
                d = json.loads((Path(folder) / name).read_text(encoding="utf-8-sig"))
            except (OSError, ValueError):
                continue  # the step itself reports a file that it cannot read
            if isinstance(d, dict) and d.get(KEY, False) is not False:
                return True
    return False


def on(*folders: Path | str | None, policy: dict | None = None) -> bool:
    """``policy`` is a set-up or a manifest that has been read already."""
    return _set(VARIABLE) or in_files(*folders) or (policy or {}).get(KEY, False) is not False


def refuse_ai(*folders: Path | str | None, policy: dict | None = None) -> None:
    """Call before anything is sent to an AI."""
    if on(*folders, policy=policy):
        raise AIBlocked("Strict mode is on, so no AI may be used. Nothing was sent. Run this step without the AI option, "
                        f"or have the person responsible switch off {KEY} in policy.json and {VARIABLE}.")


def refuse_assistant(*folders: Path | str | None) -> None:
    """Call at the start of each command."""
    if (_started_by_assistant or any(map(_set, ASSISTANT))) and on(*folders):
        raise AIBlocked("Strict mode is on, so an AI assistant may not run the close. Nothing was run. "
                        "A person can run the same command in a terminal.")


def record(*folders: Path | str | None, policy: dict | None = None) -> dict[str, bool]:
    """For the run manifest: ``{"no_ai": True}`` in strict mode, otherwise nothing."""
    return {KEY: True} if on(*folders, policy=policy) else {}
