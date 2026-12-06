from common import *

NAV = [("live", "Live", "Live"), ("cycle", "Auto cycle", "Auto cycle"), ("log", "Event log", "Event log"),
       ("api", "API", "API"), ("users", "Users", "Users"), ("settings", "Settings", "Settings")]


def shell(active, title, sub, content, extra_css="", top_extra="", clock="10:57:43"):
    items = []
    for ic, key, lab in NAV:
        badge = ""
        if key == "Live":
            badge = '<span class="badge live">1 moving</span>'
        if key == "Auto cycle":
            badge = '<span class="badge">C</span>'
        if key == "Event log":
            badge = '<span class="badge">214</span>'
        items.append(f'<a class="{"on" if key == active else ""}">{icon(ic, 18)}{lab}{badge}</a>')
    nav = "".join(items[:4]) + '<div class="nav-sec">Admin</div>' + "".join(items[4:])
    body = f"""
<div class="app">
  <aside class="side">
    {wordmark(34)}
    <nav class="nav">{nav}</nav>
    <div class="side-foot">
      <div class="sys">
        <div class="row"><span>Control box</span><b class="ok">● Online</b></div>
        <div class="row"><span>Gateways</span><b>4 / 4 · WiFi</b></div>
        <div class="row"><span>API</span><b>Unlocked</b></div>
      </div>
      <div class="user"><div class="avatar">AK</div><div><div class="n">Ali Kadhim</div><div class="r">Operator · PIN login</div></div>
        <span style="margin-left:auto;color:#7684a3">{icon("more", 18)}</span></div>
    </div>
  </aside>
  <main class="main">
    <header class="topbar">
      <div><h1>{title}</h1><div class="sub">{sub}</div></div>
      <div class="spacer"></div>
      {top_extra}
      <div class="seg"><span>AR</span><span>FA</span><span class="on">EN</span></div>
      <div style="text-align:right;line-height:1.25"><div style="font-weight:700;font-size:15px" class="num">{clock}</div><div class="sub" style="font-size:12px">Sun 6 Dec 2026</div></div>
      <span class="btn stop" style="height:40px">{icon("octagon", 18, "#fff")}Stop all groups</span>
    </header>
    {content}
  </main>
</div>"""
    return page(title + " · Mobile Shelving Control", body, 1440, 900, extra_css)


SRC = {"Screen": ("src-screen", "touch"), "Button": ("src-button", "button"), "PC": ("src-pc", "monitor"),
       "Phone": ("src-phone", "phone"), "Auto": ("src-auto", "cycle"), "API": ("src-api", "api")}


def chip(src, label=None):
    cls, ic = SRC[src]
    return f'<span class="chip {cls}">{icon(ic, 12, sw=2)}{label or src}</span>'


EVENTS = [
    ("10:57:41", "A", "Open aisle 4", "Button", "Green button · AK", "ok", ""),
    ("10:57:02", "C", "Auto cycle → aisle 5", "Auto", "Cycle #12", "ok", ""),
    ("10:56:48", "B", "Open aisle 6", "Phone", "Zainab Al-Musawi", "bad", "aisle_occupied"),
    ("10:54:12", "D", "Open aisle 3", "PC", "Ali Kadhim", "ok", ""),
    ("10:53:05", "B", "Open aisle 2", "Screen", "Touch panel B", "ok", ""),
    ("10:51:40", "A", "Stop", "Button", "Red button · AH", "ok", ""),
    ("10:51:22", "A", "Open aisle 7", "API", "Database program", "ok", ""),
    ("10:49:02", "C", "Auto cycle started", "PC", "Ali Kadhim", "ok", ""),
    ("10:46:31", "D", "Close aisle 2", "Phone", "Mohammed Ridha", "ok", ""),
    ("10:44:15", "A", "Open aisle 2", "API", "Database program", "bad", "aisle_occupied"),
    ("10:41:57", "B", "Open aisle 5", "Screen", "Touch panel B", "ok", ""),
]


# ============================================================= dashboard
def group_card(g, n, rng, status, mode, last):
    st = group_state(g)
    row = row_svg(st["units"], st["gaps"], 750, 74, moving=st.get("moving"), sensors=st.get("sensors", ()),
                  open_aisle=st.get("open_aisle"), compact=True)
    btns = []
    for i in range(1, n + 1):
        cls = "on" if i == st.get("open_aisle") else ""
        sd = '<i></i>' if i in st.get("sensors", ()) else ""
        btns.append(f'<span class="ab {cls}">{i}{sd}</span>')
    return f"""
<section class="card gc">
  <div class="gh">
    <div class="gl">{g}</div>
    <div><div class="gt">Group {g}</div><div class="gs">{n} aisles · carriages {rng}</div></div>
    {status}{mode}
    <div class="last">{last}</div>
  </div>
  <div class="gv">{row}</div>
  <div class="gb">
    <span class="lbl">Open aisle</span>{"".join(btns)}
    <span class="sp"></span>
    <span class="btn sm stop" style="box-shadow:none;height:28px">{icon("octagon", 14, "#fff")}Stop {g}</span>
  </div>
</section>"""


def dashboard():
    cards = [
        group_card("A", 10, "AF–AN", '<span class="pill move"><span class="dot"></span>Opening aisle 4 · AK–AI →</span>',
                   '<span class="pill neutral">Manual</span>',
                   f'{chip("Button", "Green · AK")}<span class="num">10:57:41</span>'),
        group_card("B", 8, "BF–BL", '<span class="pill sensor"><span class="dot"></span>Person in aisle 2</span>',
                   '<span class="pill neutral">Manual</span>',
                   f'{chip("Phone", "Z. Al-Musawi")}<span class="res-bad" style="font-size:12px">Rejected 10:56</span>'),
        group_card("C", 8, "CF–CL", '<span class="pill accent"><span class="dot"></span>Auto cycle · aisle 5 · 1:19 left</span>',
                   '<span class="pill neutral">Auto</span>',
                   f'{chip("Auto", "Cycle #12")}<span class="num">10:57:02</span>'),
        group_card("D", 5, "DF–DI", '<span class="pill go"><span class="dot"></span>Ready · aisle 3 open</span>',
                   '<span class="pill neutral">Manual</span>',
                   f'{chip("PC", "A. Kadhim")}<span class="num">10:54:12</span>'),
    ]
    ev = []
    for t, g, what, src, who, res, reason in EVENTS[:10]:
        r = '<span class="res-ok">Accepted</span>' if res == "ok" else f'<span class="res-bad">{reason}</span>'
        rs = ""
        ev.append(f"""<div class="ev"><div class="et num">{t}</div><div class="eb">
<div class="e1"><span class="eg">{g}</span><b>{what}</b></div>
<div class="e2">{chip(src)}<span class="who">{who}</span><span class="sp"></span>{rs}{r}</div></div></div>""")
    chips = "".join(f'<span class="chip outline">{icon(SRC[s][1], 12, sw=2)}{s}</span>' for s in SRC)
    content = f"""
<div class="dash">
  <div class="groups">
    <div class="summary">
      <div class="kp"><span class="eyebrow">Groups online</span><b>4 / 4</b></div>
      <div class="kp"><span class="eyebrow">Moving now</span><b style="color:var(--move)">1</b><span class="ks">Group A</span></div>
      <div class="kp"><span class="eyebrow">Sensors active</span><b style="color:#b58a12">2</b><span class="ks">A4 · B2</span></div>
      <div class="kp"><span class="eyebrow">Auto cycle</span><b style="color:var(--accent)">C</b><span class="ks">aisle 5 of 8</span></div>
    </div>
    {"".join(cards)}
  </div>
  <aside class="card evp">
    <div class="evh"><h3>Event log</h3><span class="pill go" style="height:22px;font-size:11.5px"><span class="dot"></span>Live</span>
      <span class="sp"></span><span class="btn sm ghost" style="border:none;color:var(--accent)">Open full log {icon("chevr", 14)}</span></div>
    <div class="evf"><span class="chip on">All</span>{chips}</div>
    <div class="evl">{"".join(ev)}</div>
  </aside>
</div>"""
    css = """
.dash{flex:1;display:grid;grid-template-columns:1fr 368px;gap:16px;padding:16px 24px 24px;min-height:0}
.groups{display:flex;flex-direction:column;gap:12px;min-width:0}
.summary{display:flex;align-items:center;gap:8px;height:44px;white-space:nowrap;background:#fff;border:1px solid var(--line);border-radius:12px;padding:0 16px}
.kp{display:flex;align-items:center;gap:8px;padding-right:16px;margin-right:8px;border-right:1px solid var(--line-2)}
.kp b{font-size:17px;font-weight:700}.kp .ks{font-size:12px;color:var(--muted)}
.summary .legend{border:none}
.gc{padding:10px 16px;display:flex;flex-direction:column;gap:6px}
.gh{display:flex;align-items:center;gap:10px}
.gl{width:36px;height:36px;border-radius:9px;background:var(--deep);color:#fff;display:grid;place-items:center;font-weight:800;font-size:17px}
.gt{font-weight:700;font-size:15px;line-height:1.2}.gs{font-size:12px;color:var(--muted)}
.gh .pill:first-of-type{margin-left:8px}
.last{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:12px;color:var(--muted)}
.gb{display:flex;align-items:center;gap:6px}
.gb .lbl{font-size:12px;color:var(--muted);font-weight:600;margin-right:4px}
.ab{width:32px;height:28px;border-radius:7px;border:1px solid #cdd4dc;background:#fff;display:grid;place-items:center;font-weight:700;font-size:13px;position:relative;box-shadow:0 1px 0 #dde2e8}
.ab.on{background:var(--accent);border-color:var(--accent);color:#fff}
.ab i{position:absolute;top:-3px;right:-3px;width:9px;height:9px;border-radius:50%;background:var(--sensor);border:1.5px solid #fff}
.gb .sp{flex:1}
.evp{display:flex;flex-direction:column;min-height:0;overflow:hidden}
.evh{display:flex;align-items:center;gap:10px;padding:14px 16px 10px}.evh h3{font-size:15px}.evh .sp{flex:1}
.evf{display:flex;flex-wrap:wrap;gap:6px;padding:0 16px 12px;border-bottom:1px solid var(--line)}
.evl{flex:1;overflow:hidden}
.ev{display:flex;gap:10px;padding:9px 16px;border-bottom:1px solid var(--line-2)}
.et{font-size:12px;color:var(--muted);font-weight:600;width:56px;padding-top:1px}
.eb{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px}
.e1{display:flex;align-items:center;gap:8px;font-size:13.5px}
.eg{width:20px;height:20px;border-radius:5px;background:var(--soft);border:1px solid var(--line);font-size:11px;font-weight:700;display:grid;place-items:center}
.e2{display:flex;align-items:center;gap:8px;font-size:12px}.e2 .who{color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}.e2 .sp{flex:1}
.e2 .res-ok,.e2 .res-bad{font-size:12px}
"""
    return shell("Live", "Live — all groups", "4 groups · updated every 250 ms", content, css)


# ============================================================= auto cycle
def autocycle():
    st = group_state("C")
    st_sensors = {5}
    row = row_svg(st["units"], st["gaps"], 716, 120, sensors=st_sensors, open_aisle=5, compact=True)
    tl = []
    times = ["10:49", "10:51", "10:53", "10:55", "10:57", "—", "—", "—"]
    for i in range(1, 9):
        if i < 5:
            cls, lab, ic = "done", "Done · 2:00", icon("check", 14, "#fff", 2.6)
        elif i == 5:
            cls, lab, ic = "cur", "Occupied", icon("person", 14, "#3a2f08", 2.4)
        elif i == 6:
            cls, lab, ic = "next", "Opens next", ""
        else:
            cls, lab, ic = "", "Pending", ""
        tl.append(f'<div class="ts {cls}"><div class="tbar">{ic}</div><div class="tn">Aisle {i}</div><div class="tt">{lab}</div><div class="tm num">{times[i-1]}</div></div>')
    grp = "".join(f'<div class="gopt{" on" if g == "C" else ""}"><b>{g}</b><span>{n} aisles</span></div>' for g, n in (("A", 10), ("B", 8), ("C", 8), ("D", 5)))
    picker = "".join(f'<span class="pk{" on" if i == 1 else ""}">{i}</span>' for i in range(1, 9))
    hist = [("#12", "C", "10:49", "—", "1 → 8 · 2 min", '<span class="pill sensor" style="height:22px"><span class="dot"></span>Waiting</span>', "Ali Kadhim", "PC"),
            ("#11", "A", "08:30", "08:50", "1 → 10 · 2 min", '<span class="pill go" style="height:22px"><span class="dot"></span>Completed</span>', "Database program", "API"),
            ("#10", "B", "08:05", "08:12", "3 → 8 · 3 min", '<span class="pill stop" style="height:22px"><span class="dot"></span>Stopped</span>', "Hassan Jaber", "Phone"),
            ("#9", "D", "Sat 16:10", "16:20", "1 → 5 · 2 min", '<span class="pill go" style="height:22px"><span class="dot"></span>Completed</span>', "Ali Kadhim", "PC")]
    hrows = "".join(f'<tr><td class="n"><b>{a}</b></td><td><span class="eg2">{b}</span></td><td class="n">{c}</td><td class="n">{d}</td><td>{e}</td><td>{f}</td><td>{chip(h)} <span class="muted" style="margin-left:4px">{g}</span></td></tr>'
                    for a, b, c, d, e, f, g, h in hist)
    content = f"""
<div class="ac">
  <section class="card setup">
    <div class="card-h"><h3>Cycle settings</h3><span class="pill accent" style="margin-left:auto;height:22px"><span class="dot"></span>Running on C</span></div>
    <div class="sb">
      <div class="field"><label>Group</label><div class="gsel">{grp}</div></div>
      <div class="field"><label>Start aisle</label><div class="pkr">{picker}</div></div>
      <div class="field"><label>Minutes per aisle</label>
        <div class="stp"><span class="sbtn">{icon("minus", 18, sw=2.2)}</span><div class="sv"><b class="num">2</b><span>min</span></div><span class="sbtn">{icon("plus", 18, sw=2.2)}</span></div>
        <div class="pre"><span>1</span><span class="on">2</span><span>3</span><span>5</span><span>10</span></div></div>
      <div class="field"><label>After the last aisle</label><div class="seg" style="width:100%"><span class="on" style="flex:1;justify-content:center">Stop</span><span style="flex:1;justify-content:center">Repeat from start</span></div></div>
      <div class="sumry">{icon("clock", 16, "#5b6573")}<span>8 aisles × 2 min = <b>16 min</b> · planned end <b>11:05</b></span></div>
      <div class="acts">
        <span class="btn go" style="opacity:.4;flex:1">{icon("play", 16, "#fff")}Start</span>
        <span class="btn" style="flex:1;border-color:#e3b9a0;color:var(--move-ink);background:var(--move-soft)">{icon("pause", 16)}Pause</span>
        <span class="btn stop" style="flex:1;box-shadow:none">{icon("stopsq", 16, "#fff")}Stop</span>
      </div>
      <div class="safety">{icon("shield", 18, "#16233f", 2)}<div><b>Safety stays in the PLC.</b> The cycle waits while an aisle is occupied, pauses if the network is lost, and can be locked from the touch screen.</div></div>
    </div>
  </section>
  <div class="rc">
    <section class="card run">
      <div class="rh">
        <div class="gl">C</div>
        <div><div class="gt">Group C · cycle #12</div><div class="gs">Started 10:49:02 by Ali Kadhim (PC) · aisle 1 → 8 · 2 min each</div></div>
        <span class="pill sensor" style="margin-left:auto;height:28px;font-size:13px"><span class="dot"></span>Waiting — aisle occupied</span>
      </div>
      <div class="wait">
        <div class="wi">{icon("person", 26, "#3a2f08", 2.2)}</div>
        <div style="flex:1"><div class="wt">Aisle 5 is occupied — the sensor sees a person</div>
          <div class="ws">The 2 minutes for aisle 5 are over. Aisle 6 opens automatically as soon as aisle 5 is clear.</div></div>
        <div class="wc"><span class="eyebrow">Waiting for</span><b class="num">0:18</b></div>
      </div>
      <div class="rv">{row}</div>
      <div class="tl">{"".join(tl)}</div>
      <div class="prog"><div class="pb"><i style="width:56%"></i></div><span class="num">Aisle 5 of 8 · 10:18 elapsed · ends about 11:07</span></div>
    </section>
    <section class="card hist">
      <div class="card-h"><h3>Recent cycles</h3><span class="muted" style="font-size:12px">Started from the PC, phone or API</span><span class="btn sm" style="margin-left:auto">{icon("log", 14)}All cycles</span></div>
      <table class="t" style="margin-top:12px"><tr><th>ID</th><th>Group</th><th>Start</th><th>End</th><th>Plan</th><th>Result</th><th>Started by</th></tr>{hrows}</table>
    </section>
  </div>
</div>"""
    css = """
.ac{flex:1;display:grid;grid-template-columns:392px 1fr;gap:16px;padding:16px 24px 24px;min-height:0}
.setup{display:flex;flex-direction:column;align-self:start}
.sb{padding:16px;display:flex;flex-direction:column;gap:18px}
.gsel{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.gopt{height:56px;border:1px solid var(--line);border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}
.gopt b{font-size:18px;line-height:1.1}.gopt span{font-size:11px;color:var(--muted)}
.gopt.on{border:2px solid var(--accent);background:var(--accent-soft)}.gopt.on b,.gopt.on span{color:var(--accent)}
.pkr{display:grid;grid-template-columns:repeat(8,1fr);gap:6px}
.pk{height:36px;border:1px solid var(--line);border-radius:8px;display:grid;place-items:center;font-weight:700;font-size:14px}
.pk.on{background:var(--ink);border-color:var(--ink);color:#fff}
.stp{display:flex;align-items:center;gap:8px}
.sbtn{width:48px;height:48px;border:1px solid var(--line);border-radius:10px;display:grid;place-items:center;background:var(--soft)}
.sv{flex:1;height:48px;border:1px solid var(--line);border-radius:10px;display:flex;align-items:baseline;justify-content:center;gap:6px;padding-top:6px}
.sv b{font-size:26px;line-height:1.1}.sv span{color:var(--muted);font-weight:600}
.pre{display:flex;gap:6px;margin-top:8px}.pre span{flex:1;height:28px;border-radius:6px;background:var(--soft);display:grid;place-items:center;font-size:12.5px;font-weight:600;color:var(--muted)}
.pre span.on{background:var(--accent-soft);color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent-line)}
.sumry{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--ink-2);background:var(--soft);border-radius:8px;padding:10px 12px}
.acts{display:flex;gap:8px}.acts .btn{height:44px}
.safety{display:flex;gap:10px;font-size:12.5px;color:var(--ink-2);line-height:1.45;border-top:1px solid var(--line-2);padding-top:14px}
.safety svg{flex:none}
.rc{display:flex;flex-direction:column;gap:16px;min-width:0}
.run{padding:16px;display:flex;flex-direction:column;gap:14px}
.rh{display:flex;align-items:center;gap:12px}
.gl{width:40px;height:40px;border-radius:10px;background:var(--deep);color:#fff;display:grid;place-items:center;font-weight:800;font-size:18px}
.gt{font-weight:700;font-size:16px}.gs{font-size:12.5px;color:var(--muted)}
.wait{display:flex;align-items:center;gap:14px;background:var(--sensor-soft);border:1px solid #f0d97a;border-radius:12px;padding:12px 16px}
.wi{width:48px;height:48px;border-radius:50%;background:var(--sensor);display:grid;place-items:center;box-shadow:0 0 0 6px rgba(242,194,48,.25)}
.wt{font-weight:700;font-size:15px;color:#4d3b00}.ws{font-size:13px;color:#6d5a1a;margin-top:2px}
.wc{text-align:right}.wc b{display:block;font-size:24px;color:#4d3b00}
.rv{background:#fff}
.tl{display:grid;grid-template-columns:repeat(8,1fr);gap:6px}
.ts{display:flex;flex-direction:column;gap:2px}
.tbar{height:28px;border-radius:7px;background:var(--soft);border:1px solid var(--line);display:grid;place-items:center;margin-bottom:6px}
.ts.done .tbar{background:var(--accent);border-color:var(--accent)}
.ts.cur .tbar{background:var(--sensor);border-color:#d9a91a;box-shadow:0 0 0 3px rgba(242,194,48,.3)}
.ts.next .tbar{background:#fff;border:1.5px dashed var(--accent)}
.tn{font-weight:700;font-size:13px}.tt{font-size:11.5px;color:var(--muted)}.tm{font-size:11px;color:var(--faint)}
.ts.cur .tn{color:#7a5d00}.ts.cur .tt{color:#7a5d00;font-weight:600}.ts.next .tt{color:var(--accent);font-weight:600}
.prog{display:flex;align-items:center;gap:12px;font-size:12.5px;color:var(--muted)}
.pb{flex:1;height:6px;border-radius:3px;background:var(--line-2)}.pb i{display:block;height:100%;border-radius:3px;background:var(--accent)}
.hist{padding-bottom:4px;overflow:hidden}
.hist table.t td{height:40px}
.eg2{width:22px;height:22px;border-radius:5px;background:var(--soft);border:1px solid var(--line);font-size:11.5px;font-weight:700;display:inline-grid;place-items:center}
"""
    return shell("Auto cycle", "Automatic aisle cycle", "Open each aisle in turn for a set time", content, css, clock="10:59:20")


# ============================================================= event log
def eventlog():
    rows = [
        ("10:57:41", "A", "4", "Open", "Button", "Green button · carriage AK", "ok", "", "1:12", 1042),
        ("10:57:02", "C", "5", "Open", "Auto", "Auto cycle #12", "ok", "", "0:41", 1041),
        ("10:56:48", "B", "6", "Open", "Phone", "Zainab Al-Musawi", "bad", "aisle_occupied", "—", 1040),
        ("10:54:12", "D", "3", "Open", "PC", "Ali Kadhim", "ok", "", "0:28", 1039),
        ("10:53:05", "B", "2", "Open", "Screen", "Touch panel B", "ok", "", "0:52", 1038),
        ("10:51:40", "A", "—", "Stop", "Button", "Red button · carriage AH", "ok", "", "—", 1037),
        ("10:51:22", "A", "7", "Open", "API", "Database program · key db-01", "ok", "", "1:05", 1036),
        ("10:49:02", "C", "1", "Cycle start", "PC", "Ali Kadhim", "ok", "", "—", 1035),
        ("10:46:31", "D", "2", "Close", "Phone", "Mohammed Ridha", "ok", "", "0:31", 1034),
        ("10:44:15", "A", "2", "Open", "API", "Database program · key db-01", "bad", "aisle_occupied", "—", 1033),
        ("10:38:20", "A", "9", "Open", "PC", "Hassan Jaber", "q", "queued", "0:58", 1031),
        ("10:36:09", "C", "—", "Stop", "Phone", "Zainab Al-Musawi", "ok", "", "—", 1030),
        ("10:30:12", "A", "3", "Open", "Screen", "Touch panel A", "bad", "locked_maintenance", "—", 1028),
    ]
    trs = []
    for t, g, a, act, src, who, res, reason, dur, cid in rows:
        if res == "ok":
            r = '<span class="res-ok">Accepted</span>'
        elif res == "q":
            r = '<span class="res-q">Queued</span> <span class="muted" style="font-size:12px">· group moving</span>'
        else:
            r = f'<span class="res-bad">Rejected</span> <span class="code-tag">{reason}</span>'
        actc = {"Open": "a-open", "Close": "a-close", "Stop": "a-stop", "Cycle start": "a-cyc"}[act]
        av = "".join(w[0] for w in who.split()[:2]) if src in ("PC", "Phone") else ""
        whohtml = (f'<span class="av">{av}</span>{who}' if av else f'<span class="av sys">{icon(SRC[src][1], 12, sw=2)}</span>{who}')
        sel = " sel" if cid == 1040 else ""
        trs.append(f'<tr class="{sel.strip()}"><td class="n"><b>{t}</b><span class="muted"> · 6 Dec</span></td><td><span class="eg2">{g}</span></td><td class="n">{a}</td>'
                   f'<td><span class="act {actc}">{act}</span></td><td>{chip(src)}</td><td><div class="who">{whohtml}</div></td><td>{r}</td><td class="n muted">{dur}</td><td class="n muted mono" style="font-size:12px">#{cid}</td></tr>')
    srcs = "".join(f'<span class="chip outline">{icon(SRC[s][1], 12, sw=2)}{s}</span>' for s in SRC)
    content = f"""
<div class="el">
  <div class="stats">
    <div class="st"><span class="eyebrow">Commands today</span><b>214</b><span class="d">+18 vs. Sat</span></div>
    <div class="st"><span class="eyebrow">Accepted</span><b style="color:var(--go-ink)">208</b><span class="d">97.2 %</span></div>
    <div class="st"><span class="eyebrow">Rejected</span><b style="color:var(--stop-ink)">3</b><span class="d">2 occupied · 1 locked</span></div>
    <div class="st"><span class="eyebrow">Queued</span><b style="color:#8a6a00">3</b><span class="d">group was moving</span></div>
    <div class="st bars"><span class="eyebrow">By source</span>
      <div class="sbar2"><i style="flex:31;background:#5c79c9"></i><i style="flex:46;background:var(--go)"></i><i style="flex:52;background:#7466c4"></i><i style="flex:28;background:#3a8fae"></i><i style="flex:40;background:var(--accent)"></i><i style="flex:17;background:#b0559a"></i></div>
      <div class="sl"><span>Screen 31</span><span>Button 46</span><span>PC 52</span><span>Phone 28</span><span>Auto 40</span><span>API 17</span></div></div>
  </div>
  <section class="card tbl">
    <div class="flt">
      <div class="input" style="width:260px">{icon("search", 16)}<span class="faint">Search user, aisle, command ID…</span></div>
      <div class="input" style="width:208px">{icon("calendar", 16)}<span>Today · 6 Dec 2026</span>{icon("chev", 16, style="margin-left:auto")}</div>
      <div class="seg"><span class="on">All groups</span><span>A</span><span>B</span><span>C</span><span>D</span></div>
      <div class="input" style="width:168px"><span>Result: All</span>{icon("chev", 16, style="margin-left:auto")}</div>
      <span style="flex:1"></span>
      <span class="btn sm">{icon("download", 15)}Export CSV</span>
    </div>
    <div class="flt2"><span class="muted" style="font-size:12px;font-weight:600">Source</span><span class="chip on">All</span>{srcs}
      <span style="margin-left:auto" class="muted">Showing 13 of 214</span></div>
    <table class="t"><tr><th>Time</th><th>Group</th><th>Aisle</th><th>Command</th><th>Source</th><th>User / origin</th><th>Result</th><th>Move time</th><th>ID</th></tr>
    {"".join(trs)}</table>
    <div class="pg"><span class="muted">Rows 1–13 of 214 · kept for 12 months</span><span style="flex:1"></span>
      <span class="pgb">{icon("chevl", 16)}</span><span class="pgb on">1</span><span class="pgb">2</span><span class="pgb">3</span><span class="muted">…</span><span class="pgb">17</span><span class="pgb">{icon("chevr", 16)}</span></div>
  </section>
</div>"""
    css = """
.el{flex:1;display:flex;flex-direction:column;gap:16px;padding:16px 24px 24px;min-height:0}
.stats{display:grid;grid-template-columns:1fr 1fr 1fr 1fr 2.2fr;gap:12px}
.st{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;display:flex;flex-direction:column;gap:2px}
.st b{font-size:24px;font-weight:700;letter-spacing:-.4px}.st .d{font-size:12px;color:var(--muted)}
.sbar2{display:flex;height:10px;border-radius:5px;overflow:hidden;gap:2px;margin:8px 0 6px}
.sl{display:flex;justify-content:space-between;font-size:11.5px;color:var(--muted)}
.tbl{flex:1;display:flex;flex-direction:column;overflow:hidden}
.flt{display:flex;align-items:center;gap:10px;padding:14px 16px 10px}
.flt .input{height:36px;font-size:13px}
.flt2{display:flex;align-items:center;gap:6px;padding:0 16px 12px;font-size:12px}
.flt2 .clr{color:var(--accent);font-weight:600;margin-left:6px}
table.t td{height:38px}
table.t tr.sel td{background:#fdf5f4}
.act{font-weight:600;font-size:12.5px;padding:2px 8px;border-radius:5px}
.a-open{background:var(--accent-soft);color:var(--accent)}.a-close{background:var(--soft);color:var(--ink-2)}
.a-stop{background:var(--stop-soft);color:var(--stop-ink)}.a-cyc{background:#e8ebf2;color:#24365f}
.who{display:flex;align-items:center;gap:8px}
.av{width:22px;height:22px;border-radius:50%;background:#34466e;color:#fff;font-size:10px;font-weight:700;display:grid;place-items:center}
.av svg{flex:none;width:12px;height:12px;display:block}.av.sys{display:flex;align-items:center;justify-content:center;background:var(--soft);color:var(--muted);border:1px solid var(--line)}
.eg2{width:22px;height:22px;border-radius:5px;background:var(--soft);border:1px solid var(--line);font-size:11.5px;font-weight:700;display:inline-grid;place-items:center}
.pg{margin-top:auto;display:flex;align-items:center;gap:6px;padding:10px 16px;border-top:1px solid var(--line);font-size:12.5px}
.pgb{min-width:30px;height:30px;border:1px solid var(--line);border-radius:6px;display:grid;place-items:center;font-weight:600}
.pgb.on{background:var(--ink);color:#fff;border-color:var(--ink)}
"""
    return shell("Event log", "Event log", "Every command, who or what sent it, and what the PLC decided", content, css)


# ============================================================= API page
def apipage():
    eps = [("POST", "/aisles/command", "Open, close or stop an aisle", True),
           ("GET", "/groups", "List groups and aisle counts", False),
           ("GET", "/groups/{group}/status", "Open aisle, moving, sensors, mode", False),
           ("POST", "/autocycle", "Start the automatic cycle", False),
           ("DELETE", "/autocycle/{group}", "Stop the automatic cycle", False),
           ("GET", "/events", "Movement log by date and group", False)]
    mcls = {"GET": "m-get", "POST": "m-post", "DELETE": "m-del"}
    eph = "".join(f'<div class="ep{" on" if on else ""}"><span class="method {mcls[m]}">{m}</span><div><div class="ept mono">{p}</div><div class="epd">{d}</div></div></div>'
                  for m, p, d, on in eps)
    req = """<span class="p">{</span>
  <span class="k">"group"</span><span class="p">:</span> <span class="s">"A"</span><span class="p">,</span>
  <span class="k">"aisle"</span><span class="p">:</span> <span class="n">3</span><span class="p">,</span>
  <span class="k">"action"</span><span class="p">:</span> <span class="s">"open"</span>      <span class="c">// open | close | stop</span>
<span class="p">}</span>"""
    r202 = """<span class="p">{</span>
  <span class="k">"accepted"</span><span class="p">:</span> <span class="n">true</span><span class="p">,</span>
  <span class="k">"commandId"</span><span class="p">:</span> <span class="n">1042</span><span class="p">,</span>
  <span class="k">"state"</span><span class="p">:</span> <span class="s">"opening"</span>
<span class="p">}</span>"""
    r409 = """<span class="p">{</span>
  <span class="k">"accepted"</span><span class="p">:</span> <span class="n">false</span><span class="p">,</span>
  <span class="k">"reason"</span><span class="p">:</span> <span class="s">"aisle_occupied"</span><span class="p">,</span>
  <span class="k">"detail"</span><span class="p">:</span> <span class="s">"Sensor in aisle 3 sees a person"</span><span class="p">,</span>
  <span class="k">"retry"</span><span class="p">:</span> <span class="s">"when_clear"</span>
<span class="p">}</span>"""
    curl = """BASE=http://control-box.local:8080/api/v1
curl -X POST $BASE/aisles/command \\
  -H <span class="s">"X-API-Key: db-01_••••7f3a"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -d <span class="s">'{"group":"A","aisle":3,"action":"open"}'</span>"""
    content = f"""
<div class="ap">
  <div class="lcol">
    <section class="card">
      <div class="card-h"><h3>Endpoints</h3><span class="muted mono" style="font-size:12px;margin-left:auto">/api/v1</span></div>
      <div class="eps">{eph}</div>
    </section>
    <section class="card keyc">
      <div class="card-h"><h3>API keys</h3><span class="btn sm" style="margin-left:auto">{icon("plus", 14)}New key</span></div>
      <div class="kl">
        <div class="kr"><span class="kic">{icon("key", 16, "#8a2f6e", 2)}</span><div><b>Database program</b><div class="mono kd">db-01_••7f3a · used 10:51</div></div><span class="pill go" style="height:20px;font-size:11px;margin-left:auto">Active</span></div>
        <div class="kr"><span class="kic">{icon("key", 16, "#8a2f6e", 2)}</span><div><b>Test bench</b><div class="mono kd">test_••a91c · unused</div></div><span class="pill neutral" style="height:20px;font-size:11px;margin-left:auto">Read only</span></div>
      </div>
      <div class="kn">{icon("shield", 16, "#16233f", 2)}Local network only. Nothing is reachable from the internet. The PLC still checks every request.</div>
    </section>
  </div>
  <div class="rcol">
    <section class="card tr">
      <div class="trh"><div><div class="eyebrow">Try it</div><h2>Open, close or stop an aisle</h2></div>
        <span class="pill accent" style="margin-left:auto">Remote access unlocked on all groups</span></div>
      <div class="url"><span class="method m-post" style="font-size:12px;padding:4px 8px">POST</span>
        <span class="mono"><span class="faint">http://control-box.local:8080</span>/api/v1/aisles/command</span>
        <span class="btn primary" style="margin-left:auto;height:36px">{icon("send", 16, "#fff", 2)}Send request</span></div>
      <div class="hdrs"><div class="hd"><span class="mono hk">X-API-Key</span><span class="mono hv">db-01_••••••••••••7f3a</span></div>
        <div class="hd"><span class="mono hk">Content-Type</span><span class="mono hv">application/json</span></div></div>
      <div class="two">
        <div><div class="lbl">Request body</div><pre class="code">{req}</pre></div>
        <div><div class="lbl">cURL</div><pre class="code">{curl}</pre></div>
      </div>
    </section>
    <div class="resp">
      <section class="card rs">
        <div class="rsh"><span class="sc ok">202</span><b>Accepted</b><span class="muted" style="margin-left:auto">PLC took it · 38 ms</span></div>
        <pre class="code">{r202}</pre>
        <div class="rn">The aisle starts opening. Poll <span class="mono">GET /groups/A/status</span> or watch the event log for <span class="mono">#1042</span>.</div>
      </section>
      <section class="card rs">
        <div class="rsh"><span class="sc bad">409</span><b>Conflict</b><span class="muted" style="margin-left:auto">PLC safety logic · 41 ms</span></div>
        <pre class="code">{r409}</pre>
        <div class="rn">Nothing moves. Other reasons: <span class="code-tag">group_moving</span> <span class="code-tag">locked_maintenance</span> <span class="code-tag">stop_active</span></div>
      </section>
    </div>
    <section class="card stc">
      <div class="rsh"><span class="method m-get" style="font-size:12px;padding:3px 8px">GET</span><span class="mono" style="font-weight:600">/groups/A/status</span><span class="sc ok">200</span><span class="muted" style="margin-left:auto">Live state, same data as the touch screen</span></div>
      <pre class="code"><span class="p">{{</span> <span class="k">"group"</span>: <span class="s">"A"</span>, <span class="k">"aisles"</span>: <span class="n">10</span>, <span class="k">"mode"</span>: <span class="s">"manual"</span>, <span class="k">"ready"</span>: <span class="n">true</span>, <span class="k">"openAisle"</span>: <span class="n">4</span>, <span class="k">"state"</span>: <span class="s">"opening"</span>,
  <span class="k">"moving"</span>: <span class="p">{{</span> <span class="k">"AK"</span>: <span class="s">"right"</span>, <span class="k">"AJ"</span>: <span class="s">"right"</span>, <span class="k">"AI"</span>: <span class="s">"right"</span> <span class="p">}}</span>, <span class="k">"sensors"</span>: [ <span class="n">4</span> ],
  <span class="k">"autoCycle"</span>: <span class="n">null</span>, <span class="k">"remoteLock"</span>: <span class="n">false</span>, <span class="k">"updated"</span>: <span class="s">"2026-12-06T10:57:43+03:00"</span> <span class="p">}}</span></pre>
    </section>
  </div>
</div>"""
    css = """
.ap{flex:1;display:grid;grid-template-columns:340px 1fr;gap:16px;padding:16px 24px 24px;min-height:0}
.lcol,.rcol{display:flex;flex-direction:column;gap:16px;min-width:0}
.eps{padding:12px 8px 8px}
.ep{display:flex;gap:10px;align-items:flex-start;padding:10px 8px;border-radius:8px}
.ep.on{background:var(--accent-soft);box-shadow:inset 3px 0 0 var(--accent)}
.ep .method{margin-top:1px}
.ept{font-size:12.5px;font-weight:600}.epd{font-size:12px;color:var(--muted)}
.keyc{padding-bottom:14px}
.kl{padding:12px 16px 0;display:flex;flex-direction:column;gap:10px}
.kr{display:flex;align-items:center;gap:10px;font-size:13px}
.kic{width:32px;height:32px;border-radius:8px;background:#f6ebf3;display:grid;place-items:center;flex:none}
.kd{font-size:11.5px;color:var(--muted)}
.kn{display:flex;gap:8px;font-size:12px;color:var(--ink-2);margin:14px 16px 0;background:var(--accent-soft);padding:10px 12px;border-radius:8px;line-height:1.4}
.kn svg{flex:none}
.tr{padding:16px;display:flex;flex-direction:column;gap:12px}
.trh{display:flex;align-items:center}.trh h2{font-size:18px;letter-spacing:-.2px}
.url{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:10px;padding:6px 6px 6px 8px;font-size:14px;background:var(--soft)}
.hdrs{display:flex;gap:8px}
.hd{display:flex;border:1px solid var(--line);border-radius:8px;overflow:hidden;font-size:12px}
.hk{background:var(--soft);padding:6px 10px;color:var(--muted);border-right:1px solid var(--line)}.hv{padding:6px 10px}
.two{display:grid;grid-template-columns:1fr 1.45fr;gap:12px}.two pre.code{font-size:11.5px;overflow:hidden}
.lbl{font-size:12px;font-weight:600;color:var(--muted);margin-bottom:6px}
.two pre.code{height:132px}
.resp{display:grid;grid-template-columns:1fr 1fr;gap:16px;min-height:0}
.stc{padding:12px 16px;display:flex;flex-direction:column;gap:8px}.stc pre.code{padding:10px 14px}.stc pre.code{font-size:12px}
.rs{padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.rsh{display:flex;align-items:center;gap:10px;font-size:13px}.rsh b{font-size:15px}
.sc{font-family:var(--mono);font-weight:700;font-size:13px;padding:3px 8px;border-radius:6px}
.sc.ok{background:var(--go-soft);color:var(--go-ink)}.sc.bad{background:var(--stop-soft);color:var(--stop-ink)}
.rn{font-size:12.5px;color:var(--ink-2);line-height:1.6}.rn .mono{font-size:12px;background:var(--soft);padding:1px 5px;border-radius:4px}
"""
    return shell("API", "API for the database program", "Local HTTP/JSON · base http://control-box.local:8080/api/v1 · header X-API-Key", content, css)
