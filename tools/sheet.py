"""Parse a private, student-checked transcription. Never persist source text here."""
import re
import subprocess
from pathlib import Path

TOPICS = {
    "deferred": ("pv", "Which date is one period before the first receipt?"),
    "due": ("fv", "How long does the final deposit earn interest?"),
    "balance": ("pv", "Which payments are still outstanding?")
}


def extract(path):
    path = Path(path).resolve()
    if path.suffix.lower() == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                  text=True, capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            raise ValueError("PDF extraction failed. Use visual transcription in a private session.") from e
    return path.read_text(encoding="utf-8-sig")


def draft(path):
    """Convert numbered text to an unverified Markdown draft. Never infer a number."""
    out = ["<!-- Draft. Verify every symbol and label pv/fv before use. -->"]
    for line in extract(path).splitlines():
        m = re.match(r"^\s*#?(\d{1,3})[.):]\s*(.*)$", line)
        if m:
            out.append(f"- {m[1]} | ? | {m[2]}")
        elif line.strip() and len(out) > 1:
            out[-1] += " " + line.strip()
    if len(out) == 1:
        raise ValueError("No numbered text found. Transcribe the sheet visually.")
    return "\n".join(out)


def mapping(path):
    data = {}
    numbers = set()
    for raw in extract(path).splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "<!--")):
            continue
        match = re.fullmatch(r"- ([1-9]\d{0,2}) \| (pv|fv|other) \| (.{1,500})", line)
        if not match:
            raise ValueError("Review draft. Expected '- NUMBER | pv, fv or other | formula'.")
        number, name, formula = match.groups()
        if number in numbers or (name != "other" and name in data):
            raise ValueError("Duplicate number or annuity anchor.")
        numbers.add(number)
        if name != "other":
            data[name] = int(number)
    if not data:
        raise ValueError("Identify one ordinary annuity PV or FV entry at minimum.")
    return data
