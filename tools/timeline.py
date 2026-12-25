"""Render trusted numeric data only. No network, dependencies or learner input."""
from finance import solution


def render(q):
    s = solution(q)
    last = max(s["last"], s["target"])
    def x(t):
        return 48 + 544*t/last
    a, b = x(s["pin"]), x(s["target"])
    ticks = []
    for t in range(last+1):
        ticks.append(f'<g transform="translate({x(t)},0)"><path d="M0 121v14" stroke="currentColor"/>'
                     f'<text y="154">t={t}</text></g>')
        if s["first"] <= t <= s["last"]:
            ticks.append(f'<g transform="translate({x(t)},0)" class="plot">'
                         f'<path d="M0 119V77m-5 6 5-6 5 6" stroke="currentColor" fill="none"/>'
                         f'<text y="65">{q["p"]}</text></g>')
    hop = s["hop"]
    op = f'× {1+q["rate"]} ^ ({hop})' if hop else "Already at target"
    arc = (f'<path d="M{a} 169 Q{(a+b)/2} 249 {b} 169" fill="none" '
           'stroke="currentColor" marker-end="url(#arrow)"/>' if hop else "")
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GE2260 · Payment timeline</title>
<style>
body{{color-scheme:light dark;color:light-dark(#13332d,#d4ede6);background:Canvas;
font:16px/1.5 system-ui;margin:1rem auto;padding:0 12px;max-width:680px}}
svg{{font-size:15px;text-anchor:middle;min-width:530px;width:100%;stroke-width:2}}
.plot,.hop{{color:light-dark(#007561,#60dfbd)}}.pin{{color:light-dark(#a64812,#ffb371)}}
label{{cursor:pointer;margin-right:14px}} section{{overflow:auto}}
body:has(#p:not(:checked)) .pin,body:has(#h:not(:checked)) .hop{{visibility:hidden}}
</style><body>
<b>Plot · Pin · Hop</b> &nbsp; HKD
<p><label><input id="p" type="checkbox" checked> Show pin</label>
<label><input id="h" type="checkbox" checked> Show hop</label></p>
<section><svg viewBox="0 0 640 249" role="img" aria-label="Cash flows and valuation dates" fill="currentColor">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" orient="auto" markerWidth="5" markerHeight="5">
<path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker></defs>
<path d="M20 128H620" stroke="currentColor"/>{"".join(ticks)}
<g class="pin"><circle cx="{a}" cy="128" r="7"/>
<text x="{max(88,min(552,a))}" y="27">Pin · {s["subtotal"]}</text></g>
<g class="hop">{arc}<circle cx="{b}" cy="128" r="12" fill="none" stroke="currentColor"/>
<text x="{max(108,min(532,(a+b)/2))}" y="235">{op}</text></g></svg></section>
<div><b>Plot</b> · {q["n"]} payments from t={s["first"]} to t={s["last"]}.</div>
<div class="pin"><b>Pin</b> · HK${s["subtotal"]} at t={s["pin"]}.</div>
<div class="hop"><b>Hop</b> · {op} → HK${s["answer"]} at t={s["target"]}.</div>
</body></html>"""


def _esc(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def render_spec(spec):
    """Render a clean Plot->Pin->Hop SVG timeline from a structured numeric spec."""
    payments = spec["payments"]  # list of (tick, label)
    target = spec["target"]
    pin = spec.get("pin")  # optional (tick, label)
    ticks_list = [t for t, _ in payments] + [target] + ([pin[0]] if pin else [])
    last = max(1, max(ticks_list))

    def x(t):
        return 48 + 544 * t / last

    parts = []
    for t in range(last + 1):
        parts.append(f'<g transform="translate({x(t)},0)"><path d="M0 121v14" stroke="currentColor"/>'
                     f'<text y="154">t={t}</text></g>')
    for t, label in payments:
        parts.append(f'<g transform="translate({x(t)},0)" class="plot">'
                     f'<path d="M0 119V77m-5 6 5-6 5 6" stroke="currentColor" fill="none"/>'
                     f'<text y="65">{_esc(label)}</text></g>')
    pin_svg = ""
    hop_svg = ""
    b = x(target)
    if pin is not None:
        a = x(pin[0])
        pin_svg = (f'<g class="pin"><circle cx="{a}" cy="128" r="7"/>'
                   f'<text x="{max(88, min(552, a))}" y="27">{_esc(pin[1])}</text></g>')
        hop = target - pin[0]
        arc = (f'<path d="M{a} 169 Q{(a+b)/2} 249 {b} 169" fill="none" '
               'stroke="currentColor" marker-end="url(#arrow)"/>' if hop else "")
        hop_svg = (f'<g class="hop">{arc}<circle cx="{b}" cy="128" r="12" fill="none" stroke="currentColor"/>'
                   f'<text x="{max(108, min(532, (a+b)/2))}" y="235">{_esc(spec["hop_label"])}</text></g>')
    else:
        arcs = []
        for t, _ in payments:
            if t != target:
                a = x(t)
                arcs.append(f'<path d="M{a} 169 Q{(a+b)/2} 225 {b} 169" fill="none" '
                            'stroke="currentColor" marker-end="url(#arrow)"/>')
        hop_svg = (f'<g class="hop">{"".join(arcs)}'
                   f'<circle cx="{b}" cy="128" r="12" fill="none" stroke="currentColor"/>'
                   f'<text x="320" y="235">{_esc(spec["hop_label"])}</text></g>')
    unit = _esc(spec.get("unit", "HKD"))
    title = _esc(spec.get("title", "GE2260 · Payment timeline"))
    pin_line = f'<div class="pin"><b>Pin</b> · {_esc(spec["pin_text"])}</div>' if spec.get("pin_text") else ""
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
body{{color-scheme:light dark;color:light-dark(#13332d,#d4ede6);background:Canvas;
font:16px/1.5 system-ui;margin:1rem auto;padding:0 12px;max-width:680px}}
svg{{font-size:15px;text-anchor:middle;min-width:530px;width:100%;stroke-width:2}}
.plot,.hop{{color:light-dark(#007561,#60dfbd)}}.pin{{color:light-dark(#a64812,#ffb371)}}
label{{cursor:pointer;margin-right:14px}} section{{overflow:auto}}
body:has(#p:not(:checked)) .pin,body:has(#h:not(:checked)) .hop{{visibility:hidden}}
</style><body>
<b>Plot · Pin · Hop</b> &nbsp; {unit}
<p><label><input id="p" type="checkbox" checked> Show pin</label>
<label><input id="h" type="checkbox" checked> Show hop</label></p>
<section><svg viewBox="0 0 640 249" role="img" aria-label="Cash flows and valuation dates" fill="currentColor">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" orient="auto" markerWidth="5" markerHeight="5">
<path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker></defs>
<path d="M20 128H620" stroke="currentColor"/>{"".join(parts)}{pin_svg}{hop_svg}</svg></section>
<div><b>Plot</b> · {_esc(spec["plot_text"])}</div>
{pin_line}
<div class="hop"><b>Hop</b> · {_esc(spec["hop_text"])}</div>
</body></html>"""
