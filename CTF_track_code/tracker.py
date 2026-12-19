
import csv
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "CTF_track_code" / "ctf_log.csv"
README_FILE = BASE_DIR / "README.md"

# Count completed challenges
with open(CSV_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    total = sum(
        1 for row in reader
        if row.get("Challenge", "").strip()
    )

# Read README
# Read README
content = README_FILE.read_text(encoding="utf-8")

pattern = r"(<!-- CTF_COUNT -->\s*)\*\*\d+\*\*"

replacement = rf"\g<1>**{total}**"

updated_content, count = re.subn(pattern, replacement, content)

if count == 0:
    raise ValueError("CTF_COUNT marker or number not found!")

README_FILE.write_text(updated_content, encoding="utf-8")

print(f"Total CTFs Completed: {total}")
print("Main README updated successfully!")
