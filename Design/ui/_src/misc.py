from common import *


def _box(x, y, w, h, title, sub="", ic=None, cls="", extra=""):
    i = f'<span class="bi">{icon(ic, 20, sw=1.9)}</span>' if ic else ""
    s = f'<div class="bs">{sub}</div>' if sub else ""
    return (f'<div class="bx {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{i}'
            f'<div><div class="bt">{title}</div>{s}</div>{extra}</div>')


def architecture():
    W, H = 1600, 900
    els = []
    # --- group A detailed
    els.append('<div class="grp" style="left:48px;top:148px;width:452px;height:400px"><div class="gh2"><span class="gl2">A</span><b>Group A</b><span>10 aisles · carriages AF–AN · one cabinet</span></div></div>')
    els.append(_box(72, 204, 404, 64, "Touch screen — new UI", 'Delta DOP 7" · top view, AR / FA / EN, PIN maintenance', "touch"))
    els.append(_box(72, 300, 404, 80, "PLC — safety logic", "Delta DVP · sensors &amp; interlocks · stop always wins", "shield", "plc"))
    els.append(_box(72, 412, 194, 112, "Buttons + sensors", "Green opens · red stops<br>One sensor per aisle", "sensor", "sm"))
    els.append(_box(282, 412, 194, 112, "Relays + motors", "24 V relay boards<br>Carriage motors", "motor", "sm"))
    # --- groups B C D
    for i, (g, n) in enumerate((("B", 8), ("C", 8), ("D", 5))):
        y = 572 + i * 68
        els.append(f'<div class="grp mini" style="left:48px;top:{y}px;width:452px;height:56px"><span class="gl2">{g}</span>'
                   f'<div><b>Group {g}</b> <span class="mut">· {n} aisles</span><div class="mut sm2">Same set as group A</div></div>'
                   f'<div class="minis">{icon("touch", 16)}{icon("shield", 16)}{icon("sensor", 16)}{icon("motor", 16)}</div></div>')
    # --- gateways
    gy = [316, 576, 644, 712]
    for g, y in zip("ABCD", gy):
        els.append(f'<div class="gw" style="left:592px;top:{y}px"><span class="gwi">{icon("cpu", 16, "#16233f", 2)}</span><div><b>Gateway {g}</b><div class="mut sm2">RS-485 → WiFi</div></div></div>')
    # --- access point
    els.append(_box(842, 466, 176, 104, "WiFi access point", "Separate control network", "wifi", "ap"))
    # --- control box
    els.append('<div class="cb" style="left:1080px;top:236px;width:264px;height:520px">'
               f'<div class="cbh">{icon("cpu", 22, "#c49a45", 1.9)}<div><b>Control box</b><div class="sm2" style="color:#8e9ab4">Raspberry Pi 5 class · DIN rail · UPS</div></div></div>'
               f'<div class="mod">{icon("monitor", 18, "#d9b979", 1.9)}<div><b>Web screens</b><span>All groups live · AR / FA / EN</span></div></div>'
               f'<div class="mod">{icon("cycle", 18, "#d9b979", 1.9)}<div><b>Automatic aisle cycle</b><span>Start aisle · min per aisle</span></div></div>'
               f'<div class="mod">{icon("api", 18, "#d9b979", 1.9)}<div><b>HTTP API</b><span class="mono" style="font-size:11px">/api/v1 · X-API-Key</span></div></div>'
               f'<div class="mod">{icon("log", 18, "#d9b979", 1.9)}<div><b>Event log</b><span>Who, what, source, result</span></div></div>'
               '<div class="cbf">One service · starts at power-on</div></div>')
    # --- clients
    els.append(_box(1408, 236, 152, 120, "PC", "Browser · all groups, auto cycle, log", "monitor", "cl"))
    els.append(_box(1408, 436, 152, 120, "Android phone", "Browser over control WiFi", "phone", "cl"))
    els.append(_box(1408, 636, 152, 120, "Database program", "HTTP / JSON", "db", "cl db"))

    # --- connectors (SVG)
    L = []
    def ln(d, cls="w"):
        L.append(f'<path d="{d}" class="{cls}" />')
    # inside A
    ln("M274 270V298", "w arr2")
    ln("M169 410V382", "w arr")
    ln("M379 382V410", "w arr")
    # PLCs -> gateways (Modbus wired)
    ln("M476 340H590", "w arr2")
    for y in (600, 668, 736):
        ln(f"M500 {y}H590", "w arr2")
    # gateways -> AP (wifi dashed)
    for y in (340, 600, 668, 736):
        ln(f"M764 {y}C800 {y} 806 518 840 518", "wf")
    # AP -> control box
    ln("M1020 518H1078", "wf arr2")
    # control box -> clients
    ln("M1346 296H1406", "h arr2")
    ln("M1346 496H1406", "h arr2")
    ln("M1406 696H1346", "h arr")
    svg = ('<svg class="lines" width="1600" height="900" viewBox="0 0 1600 900"><defs>'
           '<marker id="m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 1L9 5L0 9z" fill="#5b6573"/></marker>'
           '<marker id="mt" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 1L9 5L0 9z" fill="#16233f"/></marker>'
           '</defs>' + "".join(L) + '</svg>')
    labels = [
        (500, 314, "Modbus · RS-485"),
        (770, 456, "WiFi"),
        (1356, 270, "browser"),
        (1356, 470, "browser"),
        (1356, 670, "API"),
    ]
    lab = "".join(f'<div class="lab" style="left:{x}px;top:{y}px">{t}</div>' for x, y, t in labels)
    body = f"""
<div class="arch">
  <div class="hd">
    {wordmark(40, "#16233f", "#e8ebf2", "System architecture", "Najaf Museum · Mobile Shelving Control")}
    <div class="leg">
      <span><i class="l1"></i>Modbus RS-485 (wire in cabinet)</span>
      <span><i class="l2"></i>WiFi (or network cable, option 1)</span>
      <span><i class="l3"></i>HTTP / JSON</span>
    </div>
  </div>
  <div class="colh" style="left:48px">1 · Each shelving group</div>
  <div class="colh" style="left:592px">2 · Gateway per group</div>
  <div class="colh" style="left:842px">3 · Network</div>
  <div class="colh" style="left:1080px">4 · Control software</div>
  <div class="colh" style="left:1408px">5 · Users &amp; programs</div>
  {svg}{"".join(els)}{lab}
  <div class="safe">
    <span class="si">{icon("shield", 26, "#fff", 2)}</span>
    <div><b>The PLC has the final say.</b> Commands from the screen, a push button, the PC, a phone, the auto cycle or the API are all requests.
    The PLC accepts them only if the aisle sensors and interlocks allow — no carriage ever moves into an aisle where a sensor sees a person.</div>
    <div class="sf">If the network or control box is off, the touch screens and push buttons keep working; the auto cycle pauses.</div>
  </div>
</div>"""
    css = """
body{background:#fff}
.arch{position:relative;width:1600px;height:900px;background:#fff}
.hd{position:absolute;left:48px;right:48px;top:36px;display:flex;align-items:center}
.hd .wordmark .wm-t{font-size:24px;letter-spacing:-.4px}.hd .wordmark .wm-s{font-size:13px;color:var(--muted)}
.leg{margin-left:auto;display:flex;gap:24px;font-size:12.5px;color:var(--muted)}
.leg span{display:flex;align-items:center;gap:8px}
.leg i{display:inline-block;width:28px;height:0;border-top:2px solid #5b6573}
.leg i.l2{border-top:2px dashed #5b6573}.leg i.l3{border-top:2.5px solid #16233f}
.colh{position:absolute;top:112px;font-size:11px;font-weight:700;letter-spacing:.7px;text-transform:uppercase;color:var(--faint)}
.lines{position:absolute;left:0;top:0;z-index:1}.bx,.gw,.cb,.lab{z-index:2}.grp.mini{z-index:2}
.lines path{fill:none;stroke:#5b6573;stroke-width:1.8}
.lines .wf{stroke-dasharray:6 5}
.lines .h{stroke:#16233f;stroke-width:2.5}
.lines .arr2{marker-end:url(#m);marker-start:url(#m)}
.lines .arr{marker-end:url(#m)}
.lines .h.arr2{marker-end:url(#mt);marker-start:url(#mt)}.lines .h.arr{marker-end:url(#mt)}
.grp{position:absolute;background:var(--soft);border:1px solid var(--line);border-radius:14px}
.gh2{display:flex;align-items:center;gap:10px;padding:14px 16px;font-size:12.5px;color:var(--muted)}
.gh2 b{font-size:16px;color:var(--ink)}
.gl2{width:28px;height:28px;border-radius:8px;background:var(--deep);color:#fff;display:grid;place-items:center;font-weight:800;font-size:14px;flex:none}
.grp.mini{display:flex;align-items:center;gap:12px;padding:0 16px;font-size:14px}
.mut{color:var(--muted)}.sm2{font-size:11.5px}
.minis{margin-left:auto;display:flex;gap:8px;color:var(--faint)}
.bx{position:absolute;background:#fff;border:1px solid #c9d1da;border-radius:10px;display:flex;align-items:center;gap:12px;padding:0 16px;box-shadow:var(--shadow)}
.bx .bt{font-weight:700;font-size:14.5px}.bx .bs{font-size:12px;color:var(--muted);line-height:1.35;margin-top:2px}
.bi{width:36px;height:36px;border-radius:9px;background:var(--soft);display:grid;place-items:center;color:var(--ink-2);flex:none}
.bx.plc{background:var(--accent-soft);border:2px solid var(--accent)}.bx.plc .bi{background:var(--accent);color:#fff}.bx.plc .bt{color:var(--accent);font-size:16px}
.bx.sm{flex-direction:column;align-items:flex-start;justify-content:center;gap:8px}
.bx.cl{flex-direction:column;align-items:flex-start;justify-content:center;gap:8px}
.bx.db .bi{background:#f6ebf3;color:#8a2f6e}
.bx.ap .bi{background:var(--accent-soft);color:var(--accent)}
.bx.ap{flex-direction:column;align-items:flex-start;justify-content:center;gap:6px}
.gw{position:absolute;width:172px;height:48px;background:#fff;border:1px solid #c9d1da;border-radius:10px;display:flex;align-items:center;gap:10px;padding:0 12px;font-size:13px;box-shadow:var(--shadow)}
.gwi{width:28px;height:28px;border-radius:7px;background:var(--accent-soft);display:grid;place-items:center}
.cb{position:absolute;background:var(--deep);border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:10px;color:#fff;box-shadow:var(--shadow-lg)}
.cbh{display:flex;align-items:center;gap:10px;padding-bottom:8px;border-bottom:1px solid var(--deep-line)}.cbh b{font-size:17px}
.mod{display:flex;align-items:center;gap:12px;background:var(--deep-2);border:1px solid var(--deep-line);border-radius:10px;padding:14px 12px}
.mod b{display:block;font-size:14px}.mod span{font-size:12px;color:#8e9ab4}
.cbf{margin-top:auto;font-size:12px;color:#8e9ab4;text-align:center}
.lab{position:absolute;font-size:11px;font-weight:600;color:var(--muted);background:#fff;padding:0 4px}
.safe{position:absolute;left:48px;right:48px;top:808px;height:64px;background:var(--accent);border-radius:14px;color:#fff;display:flex;align-items:center;gap:16px;padding:0 20px;font-size:13.5px;line-height:1.4}
.safe b{font-size:15px}
.si{width:40px;height:40px;border-radius:10px;background:rgba(255,255,255,.15);display:grid;place-items:center;flex:none}
.sf{flex:none;width:330px;font-size:12px;color:#d8deea;border-left:1px solid rgba(255,255,255,.25);padding-left:16px}
"""
    return page("System architecture", body, W, H, css)


def mockups():
    body = f"""
<div class="stage">
  <div class="glow"></div>
  <div class="title">
    {wordmark(40, "#c49a45", "rgba(196,154,69,.14)", "Mobile Shelving Control", "Najaf Museum")}
    <h1>One live view on <span style="color:#c49a45">every screen.</span></h1>
    <p>Touch panel, PC and Android phone share the same top view of the shelving row, the same status colours — and the same PLC safety logic.</p>
  </div>
  <div class="laptop">
    <div class="lid"><div class="cam"></div><img src="pc-dashboard.png"></div>
    <div class="base"><div class="notch"></div></div>
  </div>
  <div class="cab">
    <div class="screw" style="left:14px;top:14px"></div><div class="screw" style="right:14px;top:14px"></div>
    <div class="screw" style="left:14px;bottom:14px"></div><div class="screw" style="right:14px;bottom:14px"></div>
    <div class="hmi-f"><img src="hmi-group-a.png"><div class="brand">7" HMI · GROUP A</div></div>
    <div class="pb"><span class="g"></span><span class="r"></span><span class="lbl">OPEN · STOP</span></div>
  </div>
  <div class="phone-f"><div class="punch"></div><img src="phone-control.png"></div>
  <div class="tags">
    <span><i style="background:#e07a2f"></i>Moving</span><span><i style="background:#f2c230"></i>Sensor: person</span>
    <span><i style="background:#c8372d"></i>Stop</span><span><i style="background:#2f9e5b"></i>Ready</span><span><i style="background:transparent;border:1.5px dashed #b9c1d3"></i>Open aisle</span>
  </div>
</div>"""
    css = """
body{background:#0d1628}
.stage{position:relative;width:1600px;height:1000px;background:#0d1628;overflow:hidden}
.glow{position:absolute;left:300px;top:120px;width:1100px;height:800px;background:radial-gradient(closest-side,rgba(196,154,69,.16),rgba(14,26,31,0));}
.title{position:absolute;left:72px;top:64px;color:#fff;width:640px}
.title .wordmark .wm-t{color:#fff;font-size:15px}.title .wordmark .wm-s{color:#7684a3}
.title h1{font-size:40px;letter-spacing:-1px;line-height:1.1;margin-top:28px;font-weight:800}
.title p{font-size:16px;color:#a3aec4;margin-top:14px;line-height:1.5;width:400px}
.laptop{position:absolute;left:520px;top:188px;width:1000px}
.lid{background:#1c2326;border-radius:22px 22px 6px 6px;padding:22px 20px 26px;box-shadow:0 0 0 1.5px #3a464b inset,0 40px 80px rgba(0,0,0,.5);position:relative}
.lid img{display:block;width:960px;height:600px;border-radius:4px}
.cam{position:absolute;top:8px;left:50%;width:7px;height:7px;margin-left:-3px;border-radius:50%;background:#0b0f11;box-shadow:0 0 0 1.5px #2b3438}
.base{height:22px;margin:0 -70px;background:linear-gradient(#c9d0d4,#8e979c 70%,#5d666b);border-radius:2px 2px 16px 16px;position:relative;box-shadow:0 20px 40px rgba(0,0,0,.45)}
.notch{position:absolute;left:50%;top:0;width:150px;height:8px;margin-left:-75px;background:#7d868b;border-radius:0 0 8px 8px}
.cab{position:absolute;left:72px;top:500px;width:560px;height:440px;border-radius:12px;background:linear-gradient(135deg,#cfd5d9,#aab3b8 60%,#9aa3a8);box-shadow:0 30px 60px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.6)}
.screw{position:absolute;width:12px;height:12px;border-radius:50%;background:radial-gradient(#e6eaec,#7f888d);box-shadow:inset 0 0 0 1px rgba(0,0,0,.2)}
.hmi-f{position:absolute;left:40px;top:40px;width:480px;padding:18px 18px 30px;background:#202528;border-radius:14px;box-shadow:0 2px 0 rgba(255,255,255,.4),0 8px 18px rgba(0,0,0,.35),inset 0 0 0 1px #384146}
.hmi-f img{display:block;width:444px;height:266px;border-radius:3px}
.brand{position:absolute;bottom:8px;left:0;right:0;text-align:center;font-size:9px;letter-spacing:2px;color:#6b767b;font-weight:600}
.pb{position:absolute;left:40px;right:40px;top:368px;display:flex;align-items:center;gap:18px}
.pb span.g,.pb span.r{width:38px;height:38px;border-radius:50%;box-shadow:0 0 0 5px #2a2f32,0 4px 8px rgba(0,0,0,.4),inset 0 -4px 6px rgba(0,0,0,.25),inset 0 3px 4px rgba(255,255,255,.35)}
.pb .g{background:#2f9e5b}.pb .r{background:#c8372d}
.pb .lbl{font-size:11px;letter-spacing:2px;color:#4b555a;font-weight:700}
.phone-f{position:absolute;left:1296px;top:300px;width:262px;padding:10px;background:#15191b;border-radius:40px;box-shadow:0 0 0 2px #3b4549,0 40px 80px rgba(0,0,0,.55)}
.phone-f img{display:block;width:242px;height:524px;border-radius:30px}
.punch{position:absolute;top:18px;left:50%;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#000;z-index:2}
.tags{position:absolute;left:72px;top:360px;display:flex;flex-wrap:wrap;gap:10px;width:420px}
.tags span{display:flex;align-items:center;gap:8px;height:30px;padding:0 12px;border-radius:15px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);color:#cfdde1;font-size:13px;font-weight:500}
.tags i{width:10px;height:10px;border-radius:50%}
"""
    return page("Device mockups", body, 1600, 1000, css, body_bg="#0d1628")
