# Entry for make.fun bounty u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.
# Judge criteria: one short excuse for being late, wit + believability +
# real voice, a line you would actually send. Concrete cat negotiation.
import os
ENTRY = "Sorry I'm late — I left on time, then my neighbor's cat claimed my scooter seat and we negotiated for nine minutes. She won."
def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
