import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "CTF_track_code" / "ctf_log.csv"
README_FILE = BASE_DIR / "README.md"

# Count challenges
with open(CSV_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    total = sum(
        1 for row in reader
        if row.get("Challenge", "").strip()
    )

# Update main README
content = README_FILE.read_text(encoding="utf-8")

content = content.replace(
    "<!-- CTF_COUNT -->",
    f"**{total}**"
)

README_FILE.write_text(content, encoding="utf-8")

print(f"Total CTFs Completed: {total}")
print("Main README updated successfully!")