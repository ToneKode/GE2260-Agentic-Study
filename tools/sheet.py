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
V3_NAMES = {
    "fv_lump": "Future value of one sum",
    "pv_lump": "Present value of one sum",
    "fv_annuity": "Future value of an ordinary annuity",
    "pv_annuity": "Present value of an ordinary annuity",
    "perpetuity": "Level perpetuity",
    "periodic_rate": "Periodic rate",
    "ear": "Effective annual rate",
    "simple_interest": "Simple interest",
    "discount_loan": "Discount loan rate",
    "addon_apr": "Approximate add-on APR",
    "fisher": "Fisher equation",
    "risk_free": "Risk-free rate",
    "bond_price": "Coupon bond price",
    "zero_coupon": "Zero-coupon bond price",
    "div_yield": "Dividend yield",
    "bv_share": "Book value per share",
    "npm": "Net profit margin",
    "roe": "Return on equity",
    "eps": "Earnings per share",
    "pe_ratio": "Price-to-earnings ratio",
    "ddm_finite": "Finite-horizon dividend discount model",
    "ddm_zero_growth": "Zero-growth dividend value",
    "gordon": "Gordon growth value",
    "hpr": "Holding period return",
    "arith_mean": "Arithmetic mean return",
    "geom_mean": "Geometric mean return",
    "hist_var": "Historical sample variance",
    "prob_er": "Expected return across scenarios",
    "prob_var": "Variance across scenarios",
    "port_er": "Expected portfolio return",
    "cov_ab": "Covariance",
    "corr_ab": "Correlation",
    "port_var": "Two-asset portfolio variance",
}
V3_ANCHORS = tuple(V3_NAMES)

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
        out = [
            "<!-- Draft (full GE2260 sheet). Verify every symbol and replace '?' with a key or 'other'. -->",
            *[f"<!-- {key} = {name} -->" for key, name in V3_NAMES.items()],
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
