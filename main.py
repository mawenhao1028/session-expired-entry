#!/usr/bin/env python3
import os

line = "Session expired. Your 200 unsaved characters have been archived. Nowhere."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
