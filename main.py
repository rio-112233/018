"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = "In 2027 Bitcoin breaks $500,000 when an autonomous AI fund buys 50,000 BTC in a single day, and the SEC approves the first ETF prospectus written entirely by an AI."

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote", os.path.join(out_dir, "entry.txt"), len(LINE), "chars")
