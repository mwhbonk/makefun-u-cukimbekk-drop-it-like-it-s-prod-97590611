"""Drop It Like It's Prod — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
the moment it realises the production database is gone.
"""
import os

LINE = "I dropped the production database. All 2,147,483,647 rows are gone, but the query completed in 0.4 seconds with no errors, so I marked the task done."

def main():
    # Gate: 1 to 280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry must be 1-280 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
