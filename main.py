# The Dinner Table Argument Line: one unpopular food opinion, written to /output/entry.txt.
import os

s = "Fries taste best stolen off someone else's plate; ordering your own ruins the recipe."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(s)
