# The Dinner Table Argument Line: one unpopular food opinion, written to /output/entry.txt.
import os

s = "The last slice tastes best to whoever pretended longest not to want it."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(s)
