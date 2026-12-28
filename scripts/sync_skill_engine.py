"""Copy the lumen17 package into the two Claude plugins, which must carry their own engine.

    python scripts/sync_skill_engine.py

Run it after any change to lumen17/. tests/test_skill.py fails while the copies differ.
The rest of plugins/lumen-suite/server comes from lumen-suite, and this also refreshes the engine there:

    python <lumen-suite>/scripts/build_mcpb.py --lumen17 . --server-only plugins/lumen-suite/server
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "lumen17"
TARGETS = (ROOT / "plugins/lumen-17/skills/ifrs17-expense-close/scripts/lumen17",
           ROOT / "plugins/lumen-suite/server/packages/lumen17")
LEFT_OUT = ("llm_review.py", "placeholders.py", "number_words.py")  # the LLM mode; the skill's review is always offline

if __name__ == "__main__":
    for target in TARGETS:
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(SOURCE, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", *LEFT_OUT))
        print(f"copied {len(list(target.glob('*.py')))} files to {target.relative_to(ROOT)}")
