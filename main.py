"""Write the competition entry to /output/entry.txt.

The entry is one spoken line: the excuse a developer blurts out in the
first second after deleting the production database.
"""

ENTRY = "It ran in 0.04 seconds! That's how I knew it worked \u2014 and how I knew the whole database was gone forever."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
