from common import *

PCSS = """
.ph-top{background:var(--deep);color:#fff;padding:8px 16px 16px;flex:none;box-shadow:inset 0 -2px 0 var(--gold)}
.ph-row{display:flex;align-items:center;gap:10px}
.ph-row .t{font-weight:700;font-size:17px;letter-spacing:-.2px}
.ph-row .s{font-size:12px;color:#8e9ab4}
.ph-av{margin-left:auto;width:34px;height:34px;border-radius:50%;background:#34466e;display:grid;place-items:center;font-weight:700;font-size:12px}
.gtabs{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:14px}
.gtab{height:52px;border-radius:10px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.gtab b{font-size:17px;line-height:1}.gtab span{font-size:10.5px;color:#8e9ab4;display:flex;align-items:center;gap:4px}
.gtab span i{width:7px;height:7px;border-radius:50%}
.gtab.on{background:#fff;color:var(--ink);border-color:#fff}.gtab.on span{color:var(--muted)}
.ph-body{flex:1;padding:12px 16px 0;display:flex;flex-direction:column;gap:12px;min-height:0}
.pc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px}
.pch{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.pch b{font-size:16px}
.sec{font-size:12px;font-weight:700;color:var(--muted);letter-spacing:.4px;text-transform:uppercase;margin:2px 2px 0}
.pgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.pbtn{height:58px;border-radius:12px;background:#fff;border:1px solid #c9d1da;box-shadow:0 2px 0 #d5dbe2;display:grid;place-items:center;font-size:22px;font-weight:700;position:relative}
.pbtn.on{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 2px 0 #0b1426}
.pbtn i{position:absolute;top:6px;right:6px;width:9px;height:9px;border-radius:50%;background:var(--sensor);box-shadow:0 0 0 2px rgba(255,255,255,.6)}
.pev{display:flex;align-items:center;gap:8px;font-size:12.5px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.pstop{height:64px;border-radius:16px;background:linear-gradient(#d4433a,#b92f26);color:#fff;display:flex;align-items:center;justify-content:center;gap:10px;font-weight:800;font-size:20px;letter-spacing:1px;box-shadow:0 3px 0 #8a2119,0 8px 20px rgba(200,55,45,.25)}
.tabbar{flex:none;height:76px;background:#fff;border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(4,1fr);padding-top:8px;margin-top:12px}
.tabbar span{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:600;color:var(--faint)}
.tabbar span.on{color:var(--accent)}
.tabbar span.on svg{background:var(--accent-soft);border-radius:12px;padding:3px 14px;box-sizing:content-box}
"""


def sbar(t="10:57"):
    batt = '<svg width="24" height="12" viewBox="0 0 24 12"><rect x=".5" y=".5" width="20" height="11" rx="3" fill="none" stroke="#fff" stroke-opacity=".6"/><rect x="2" y="2" width="14" height="8" rx="1.5" fill="#fff"/><rect x="21.5" y="4" width="2" height="4" rx="1" fill="#fff" fill-opacity=".6"/></svg>'
    sig = '<svg width="16" height="12" viewBox="0 0 16 12" fill="#fff"><rect x="0" y="8" width="3" height="4" rx=".5"/><rect x="4.3" y="5.5" width="3" height="6.5" rx=".5"/><rect x="8.6" y="3" width="3" height="9" rx=".5"/><rect x="12.9" y="0" width="3" height="12" rx=".5" fill-opacity=".35"/></svg>'
    return f'<div class="sbar"><span>{t}</span><span class="ic">{icon("wifi", 15, "#fff", 2.2)}{sig}{batt}</span></div>'


def tabbar(active):
    items = [("live", "Live"), ("cycle", "Auto cycle"), ("log", "Log"), ("menu", "More")]
    return '<div class="tabbar">' + "".join(
        f'<span class="{"on" if l == active else ""}">{icon(i, 20, sw=2)}{l}</span>' for i, l in items) + '</div>'


def gtabs(on):
    dots = {"A": "#e07a2f", "B": "#f2c230", "C": "#c49a45", "D": "#4cc985"}
    lab = {"A": "Moving", "B": "Sensor", "C": "Auto", "D": "Ready"}
    return '<div class="gtabs">' + "".join(
        f'<div class="gtab{" on" if g == on else ""}"><b>{g}</b><span><i style="background:{dots[g]}"></i>{lab[g]}</span></div>'
        for g in "ABCD") + '</div>'


def control():
    A = group_state("A")
    row = row_svg(A["units"], A["gaps"], 334, 132, moving=A["moving"], sensors=A["sensors"], open_aisle=4,
                  compact=True, tiny=True)
    btns = "".join(f'<div class="pbtn{" on" if n == 4 else ""}">{n}{"<i></i>" if n == 4 else ""}</div>' for n in range(1, 11))
    body = f"""
<div class="phone">
  {sbar()}
  <div class="ph-top">
    <div class="ph-row">{mark(30, "#c49a45", "rgba(196,154,69,.14)")}<div><div class="t">Shelving Control</div><div class="s">Najaf Museum · 4 groups online</div></div><div class="ph-av">ZA</div></div>
    {gtabs("A")}
  </div>
  <div class="ph-body">
    <div class="pc">
      <div class="pch"><b>Group A</b><span class="muted" style="font-size:12px">10 aisles</span>
        <span class="pill go" style="margin-left:auto;height:22px;font-size:11px"><span class="dot"></span>READY</span></div>
      <div class="pill move" style="height:24px;font-size:11.5px;margin-bottom:10px"><span class="dot"></span>Opening aisle 4 · AK, AJ, AI moving →</div>
      {row}
      <div class="legend" style="margin:8px 0 0;justify-content:flex-start;font-size:11px;gap:12px"><span><i class="lg-move"></i>Moving</span><span><i class="lg-sensor"></i>Person</span><span><i class="lg-open"></i>Open aisle</span></div>
    </div>
    <div class="sec">Tap an aisle to open it</div>
    <div class="pgrid">{btns}</div>
    <div class="pev">{icon("clock", 15, "#8a94a1")}<b class="num" style="color:var(--muted)">10:57:41</b><span>Aisle 4 open</span><span class="chip src-button" style="height:20px">{icon("button", 11, sw=2)}Button AK</span><span class="res-ok" style="margin-left:auto;font-size:12px">OK</span></div>
    <div class="pstop" style="margin-top:auto">{icon("octagon", 26, "#fff")}STOP GROUP A</div>
  </div>
  {tabbar("Live")}
  <div class="navpill"></div>
</div>"""
    return page("Phone control", body, 390, 844, PCSS)


def autocycle():
    C = group_state("C")
    row = row_svg(C["units"], C["gaps"], 326, 84, open_aisle=5, compact=True, tiny=True)
    R = 78
    circ = 2 * 3.14159 * R
    frac = 41 / 120
    ring = f"""<svg width="168" height="168" viewBox="0 0 188 188">
<circle cx="94" cy="94" r="{R}" fill="none" stroke="#e8ebf2" stroke-width="14"/>
<circle cx="94" cy="94" r="{R}" fill="none" stroke="#16233f" stroke-width="14" stroke-linecap="round"
 stroke-dasharray="{circ*frac:.1f} {circ:.1f}" transform="rotate(-90 94 94)"/>
<text x="94" y="72" text-anchor="middle" font-family="Inter" font-size="12" font-weight="600" fill="#5b6573">AISLE</text>
<text x="94" y="112" text-anchor="middle" font-family="Inter" font-size="44" font-weight="800" fill="#1d232b">5</text>
<text x="94" y="136" text-anchor="middle" font-family="Inter" font-size="13" font-weight="600" fill="#16233f">1:19 left</text>
</svg>"""
    steps = ""
    for i in range(1, 9):
        cls = "d" if i < 5 else ("c" if i == 5 else "")
        steps += f'<div class="stp2 {cls}"><i></i><span>{i}</span></div>'
    body = f"""
<div class="phone">
  {sbar()}
  <div class="ph-top" style="padding-bottom:14px">
    <div class="ph-row">{icon("back", 22, "#fff", 2)}<div><div class="t">Auto cycle</div><div class="s">Group C · cycle #12</div></div>
      <span class="pill dark" style="margin-left:auto"><span class="dot" style="background:#c49a45;box-shadow:0 0 0 3px rgba(196,154,69,.25)"></span>Running</span></div>
  </div>
  <div class="ph-body">
    <div class="pc" style="display:flex;flex-direction:column;align-items:center;padding:12px 12px 10px">
      {ring}
      <div style="font-size:13px;color:var(--muted);margin-top:6px">Next: <b style="color:var(--ink)">aisle 6</b> at about <b style="color:var(--ink)">10:59:02</b></div>
      <div class="steps">{steps}</div>
      <div style="width:100%;margin-top:12px">{row}</div>
    </div>
    <div class="pc" style="padding:4px 12px">
      <div class="kv"><span>Plan</span><b>Aisle 1 → 8 · 2 min each · then stop</b></div>
      <div class="kv" style="border:none"><span>Started by</span><b>Ali Kadhim · PC · 10:49</b></div>
    </div>
    <div class="note2">{icon("person", 16, "#7a5d00", 2)}If an aisle is occupied the cycle waits and continues when it is clear.</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
      <div class="btn" style="height:56px;border-radius:14px;font-size:16px;background:var(--move-soft);border-color:#e9c3a6;color:var(--move-ink)">{icon("pause", 18)}Pause</div>
      <div class="btn stop" style="height:56px;border-radius:14px;font-size:16px">{icon("stopsq", 18, "#fff")}Stop cycle</div>
    </div>
  </div>
  {tabbar("Auto cycle")}
  <div class="navpill"></div>
</div>"""
    css = PCSS + """
.steps{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;width:100%;margin-top:14px}
.stp2{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11px;font-weight:700;color:var(--faint)}
.stp2 i{display:block;width:100%;height:6px;border-radius:3px;background:var(--line-2)}
.stp2.d i{background:var(--accent)}.stp2.d{color:var(--accent)}
.stp2.c i{background:linear-gradient(90deg,var(--accent) 66%,var(--accent-line) 66%)}.stp2.c{color:var(--ink)}
.kv{display:flex;justify-content:space-between;font-size:13.5px;padding:9px 0;border-bottom:1px solid var(--line-2)}
.kv span{color:var(--muted)}
.note2{display:flex;gap:8px;align-items:flex-start;font-size:12.5px;color:#5a4500;background:var(--sensor-soft);border:1px solid #f0d97a;border-radius:12px;padding:10px 12px;line-height:1.4}
.note2 svg{flex:none;margin-top:1px}
"""
    return page("Phone auto cycle", body, 390, 844, css)
