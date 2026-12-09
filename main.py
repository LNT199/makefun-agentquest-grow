import os

ENTRY = "Show a live bar on every profile counting today's check-ins toward 500: when it fills, everyone who checked in mints a dated Daily Goal badge, never mintable again, so holders invite friends to fill the bar."
OUTPUT_FILE = "entry.txt"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")

if __name__ == "__main__":
    main()
