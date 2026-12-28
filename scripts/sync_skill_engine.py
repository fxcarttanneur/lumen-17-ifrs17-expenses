"""Copy the lumen17 package into the Claude skill, which must carry its own engine.

    python scripts/sync_skill_engine.py

Run it after any change to lumen17/. tests/test_skill.py fails while the copies differ.
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "lumen17"
TARGET = ROOT / "plugins/lumen-17/skills/ifrs17-expense-close/scripts/lumen17"
LEFT_OUT = ("llm_review.py", "placeholders.py", "number_words.py")  # the LLM mode; the skill's review is always offline

if __name__ == "__main__":
    shutil.rmtree(TARGET, ignore_errors=True)
    shutil.copytree(SOURCE, TARGET, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", *LEFT_OUT))
    print(f"copied {len(list(TARGET.glob('*.py')))} files to {TARGET.relative_to(ROOT)}")
