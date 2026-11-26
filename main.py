# v2 — writer + read-back validator (step 2 of the entry program)
# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only whitespace. This program asserts that and more on read-back.

import os

LINE = "I'm in the cat's mouth. Again. She carries me everywhere like I'm her baby. I am not her baby."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")

with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Read-back validation: fail loudly if the gate is not met.
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

assert text == LINE + "\n", "entry.txt does not match the winning line"
body = text.rstrip("\n")
assert 1 <= len(body) <= 120, "entry must be 1-120 characters, got %d" % len(body)
assert body.strip() != "", "entry must not be only whitespace"
assert "\n" not in body, "entry must be a single line"
assert body == body.strip(), "entry must not have leading/trailing space"
assert body == LINE, "entry does not match the winning line"

