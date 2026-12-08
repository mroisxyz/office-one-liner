import os

ENTRY = (
    "The coffee machine broke and got fixed by lunch; "
    "the production bug got a meeting invite."
)

GATE_MAX = 280

assert 1 <= len(ENTRY) <= GATE_MAX, "entry over the gate limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
