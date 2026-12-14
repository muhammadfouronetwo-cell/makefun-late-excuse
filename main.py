# Entry for make.fun bounty u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.
# Judge criteria: one short excuse for being late, wit + believability +
# real voice, a line you would actually send. Concrete cat negotiation.
# Revision: shortened the punchline so it lands like a real text message.
import os

ENTRY = (
    "Sorry I'm late — I left on time, then my neighbor's cat claimed "
    "my scooter seat and we negotiated for nine minutes. She won."
)
MAX_CHARS = 200


def validate(entry):
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert entry.strip() == entry
    assert "\n" not in entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
