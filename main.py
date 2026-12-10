import os
from pathlib import Path

ENTRY = "When the migration finished, I realized the backup I had trusted for a year was a zero-byte file named “final_backup_REAL”, and production was already empty."

def main():
    # One sentence: the only full stop is the final one.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.endswith(".")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
