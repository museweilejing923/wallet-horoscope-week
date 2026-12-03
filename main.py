"""Wallet horoscope: a sure thing, a retrograde stop-loss, snacks over leverage."""
import os, sys
ENTRY = "Your wallet meets a 'sure thing' this week. Mercury's in retrograde; so is your stop-loss. Hold snacks, not leverage."
MAX_LEN = 140
MAX_WORDS = 20
CLOSING = "."
REQUIRED_PARTS = ("sure thing", "stop-loss", "Hold snacks, not leverage")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Stop with a clear reason on stderr and a failing exit code."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the horoscope fits the gate shape."""
    if line.strip() == "": reject("horoscope is blank")
    if line != line.strip(): reject("horoscope carries edge whitespace")
    if len(line) > MAX_LEN: reject(f"horoscope runs past {MAX_LEN} characters")
    if len(line.split()) > MAX_WORDS: reject(f"horoscope runs past {MAX_WORDS} words")
    if any(ord(ch) < 32 for ch in line): reject("horoscope carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("horoscope is not encodable as UTF-8")
def validate_voice(line):
    """Check the horoscope keeps each named beat and its closing advice."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"horoscope is missing required beat: {part!r}")
    if not line.endswith(CLOSING): reject(f"horoscope must close with {CLOSING!r}")
def check_entry(line):
    """Run every horoscope check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
