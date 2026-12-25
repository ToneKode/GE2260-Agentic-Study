"""Parse a private, student-checked transcription. Never persist source text here."""
import re
import subprocess
from pathlib import Path

TOPICS = {
    "deferred": ("pv", "Which date is one period before the first receipt?"),
    "due": ("fv", "How long does the final deposit earn interest?"),
    "balance": ("pv", "Which payments are still outstanding?")
}

# Canonical semantic anchor keys for full-course GE2260 formula sheets (v3).
# Never hardcode term-specific formula numbers here; students verify their own sheet.
V3_ANCHORS = (
    "fv_lump", "pv_lump",
    "fv_annuity", "pv_annuity", "perpetuity",
    "periodic_rate", "ear", "simple_interest", "discount_loan", "addon_apr", "fisher", "risk_free",
    "bond_price", "zero_coupon",
    "div_yield", "bv_share", "npm", "roe", "eps", "pe_ratio",
    "ddm_finite", "ddm_zero_growth", "gordon",
    "hpr", "arith_mean", "geom_mean", "hist_var", "prob_er", "prob_var",
    "port_er", "cov_ab", "corr_ab", "port_var",
)

V3_ALIASES = {"pv": "pv_annuity", "fv": "fv_annuity"}


def extract(path):
    path = Path(path).resolve()
    if path.suffix.lower() == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                  text=True, capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            raise ValueError("PDF extraction failed. Use visual transcription in a private session.") from e
    return path.read_text(encoding="utf-8-sig")


def draft(path, full=False):
    """Convert numbered text to an unverified Markdown draft. Never infer a number."""
    if full:
        keys = ", ".join(V3_ANCHORS)
        out = [
            "<!-- Draft (full GE2260 sheet). Verify every symbol and replace '?' with a key or 'other'. -->",
            f"<!-- Keys: {keys} -->",
            "<!-- Unlisted (memorise, do not assign a sheet number): annuity_due, margin_call, real_fx -->",
        ]
    else:
        out = ["<!-- Draft. Verify every symbol and label pv/fv before use. -->"]
    header_len = len(out)
    for line in extract(path).splitlines():
        m = re.match(r"^\s*#?(\d{1,3})[.):]\s*(.*)$", line)
        if m:
            out.append(f"- {m[1]} | ? | {m[2]}")
        elif line.strip() and len(out) > header_len:
            out[-1] += " " + line.strip()
    if len(out) == header_len:
        raise ValueError("No numbered text found. Transcribe the sheet visually.")
    return "\n".join(out)


def mapping(path, version=1):
    allowed = set(V3_ANCHORS) | set(V3_ALIASES) if version == 3 else {"pv", "fv"}
    data = {}
    numbers = set()
    for raw in extract(path).splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "<!--")):
            continue
        match = re.fullmatch(r"- ([1-9]\d{0,2}) \| ([a-z_]+) \| (.{1,500})", line)
        if not match:
            hint = "canonical key or other" if version == 3 else "pv, fv or other"
            raise ValueError(f"Review draft. Expected '- NUMBER | {hint} | formula'.")
        number, name, formula = match.groups()
        if name != "other":
            if name not in allowed:
                hint = "canonical key or other" if version == 3 else "pv, fv or other"
                raise ValueError(f"Unknown anchor label '{name}'. Expected {hint}.")
            if version == 3:
                name = V3_ALIASES.get(name, name)
        if number in numbers or (name != "other" and name in data):
            raise ValueError("Duplicate number or formula anchor.")
        numbers.add(number)
        if name != "other":
            data[name] = int(number)
    if not data:
        msg = ("Identify at least one verified formula anchor." if version == 3
               else "Identify one ordinary annuity PV or FV entry at minimum.")
        raise ValueError(msg)
    return data
