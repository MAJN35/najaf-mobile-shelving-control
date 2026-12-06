from common import *


def hmi_group_a(lang="en"):
    A = group_state("A")
    if lang == "en":
        T = dict(group="Group A", gs="10 aisles · Manual mode", ready="READY", clock="10:57",
                 live="Live view", moving="Carriages AK–AI moving right", lg_move="Moving", lg_sensor="Sensor: person",
                 lg_open="Open aisle", aisle="Aisle", open_state="Opening…", fixed="Fixed", w="Aisle", stop="STOP",
                 ev_t="10:57:41", ev="Aisle 4 open requested", ev_src="Green button · AK", ev_res="Accepted",
                 more="Log", hint="Tap an aisle to open it", d=str, langs=("AR", "FA", "EN"), on=2, font="Inter, sans-serif")
    else:
        T = dict(group="المجموعة A", gs="١٠ ممرات · وضع يدوي", ready="جاهز", clock="١٠:٥٧",
                 live="العرض المباشر", moving="العربات AK–AI تتحرك لليمين", lg_move="تتحرك", lg_sensor="الحساس: شخص",
                 lg_open="ممر مفتوح", aisle="ممر", open_state="جارٍ الفتح…", fixed="ثابت", w="ممر", stop="إيقاف",
                 ev_t="١٠:٥٧:٤١", ev="طلب فتح الممر ٤", ev_src="الزر الأخضر · AK", ev_res="مقبول",
                 more="السجل", hint="", d=ar, langs=("عربي", "فارسی", "EN"), on=0, font="Vazirmatn, Tahoma, sans-serif")
    d = T["d"]
    row = row_svg(A["units"], A["gaps"], 742, 214, moving=A["moving"], sensors=A["sensors"], open_aisle=4,
                  open_state=T["open_state"], aisle_word=T["aisle"], num=d, fixed_word=T["fixed"], font=T["font"])
    langs = "".join(f'<span class="{"on" if i == T["on"] else ""}">{l}</span>' for i, l in enumerate(T["langs"]))
    btns = []
    for n in range(1, 11):
        on = n == 4
        extra = '<i class="sdot"></i>' if n == 4 else ""
        prog = ('<i style="position:absolute;left:8px;right:8px;bottom:7px;height:4px;border-radius:2px;background:rgba(255,255,255,.25)">'
                '<i style="display:block;width:82%;height:100%;border-radius:2px;background:#fff"></i></i>') if on else ""
        btns.append(f'<div class="abtn{" on" if on else ""}"><span class="w">{T["w"]}</span><span class="d">{d(n)}</span>{extra}{prog}</div>')
    body = f"""
<div class="hmi">
  <div class="hmi-bar">
    {mark(30, "#c49a45", "rgba(196,154,69,.14)")}
    <div style="display:flex;align-items:baseline;gap:10px"><span class="g">{T["group"]}</span><span class="gs">{T["gs"]}</span></div>
    <div class="sp"></div>
    <div class="ready"><i></i>{T["ready"]}</div>
    <div class="clock">{T["clock"]}</div>
    <div class="lang">{langs}</div>
    <div class="menu">{icon("menu", 22, "#fff", 2)}</div>
  </div>
  <div class="hmi-body">
    <div class="live">
      <div class="live-h"><b>{T["live"]}</b><span class="pill move" style="height:22px"><span class="dot"></span>{T["moving"]}</span>
        <div class="legend"><span><i class="lg-move"></i>{T["lg_move"]}</span><span><i class="lg-sensor"></i>{T["lg_sensor"]}</span><span><i class="lg-open"></i>{T["lg_open"]}</span></div>
      </div>
      <div dir="ltr">{row}</div>
    </div>
    <div class="aisles" dir="ltr">
      {"".join(btns)}
      <div class="stopbtn">{icon("octagon", 24, "#fff")}<span>{T["stop"]}</span></div>
    </div>
    <div class="evline">
      {icon("clock", 16, "#8a94a1")}
      <span class="t">{T["ev_t"]}</span>
      <b style="font-weight:600">{T["ev"]}</b>
      <span class="chip src-button">{icon("button", 12)}{T["ev_src"]}</span>
      <span class="res-ok">{T["ev_res"]}</span>
      <span class="more">{T["more"]}{icon("chevl" if lang == "ar" else "chevr", 14)}</span>
    </div>
  </div>
</div>"""
    css = ""
    if lang == "ar":
        css = """.hmi-bar .lang span{width:auto;padding:0 10px;font-size:13px}
.hmi-bar .g{font-size:20px}.abtn .w{letter-spacing:0;font-size:12px}.abtn .d{font-size:27px}
.stopbtn{font-size:24px;letter-spacing:0}.abtn .sdot{right:auto;left:7px}"""
    return page("HMI Group A" + (" (Arabic)" if lang == "ar" else ""), body, 800, 480, css,
                lang=lang, dir_="rtl" if lang == "ar" else "ltr")


def hmi_maintenance():
    inputs = [("X0", "S1", 0), ("X1", "S2", 0), ("X2", "S3", 0), ("X3", "S4", 1),
              ("X4", "S5", 0), ("X5", "S6", 0), ("X6", "S7", 0), ("X7", "S8", 0),
              ("X10", "S9", 0), ("X11", "S10", 0), ("X12", "Green", 0), ("X13", "Red", 0),
              ("X14", "Lim L", 1), ("X15", "Lim R", 0), ("X16", "M-OL", 0), ("X17", "Estop", 1)]
    outputs = [("Y0", "AK →", 1), ("Y1", "AK ←", 0), ("Y2", "AJ →", 1), ("Y3", "AJ ←", 0),
               ("Y4", "AI →", 1), ("Y5", "AI ←", 0), ("Y6", "Beacon", 1), ("Y7", "Buzzer", 0)]

    def io(lst, kind):
        cells = []
        for addr, lab, on in lst:
            if kind == "in":
                col = "#f2c230" if (on and (lab[0]=="S" and lab[1:].isdigit())) else ("#2f9e5b" if on else "#d5dbe2")
            else:
                col = "#e07a2f" if on else "#d5dbe2"
            glow = f"box-shadow:0 0 0 3px {col}33" if on else ""
            cells.append(f'<div class="io{" on" if on else ""}"><i style="background:{col};{glow}"></i><b>{addr}</b><span>{lab}</span></div>')
        return "".join(cells)

    sensors = []
    for n in range(1, 11):
        st = "Person" if n == 4 else ("Tested" if n <= 3 else "")
        cls = "occ" if n == 4 else ("ok" if n <= 3 else "")
        sensors.append(f'<div class="sn {cls}"><span class="sl">{n}</span><span class="ss">{st or "—"}</span></div>')

    body = f"""
<div class="hmi">
  <div class="hmi-bar" style="background:#1a1f24">
    <div class="menu" style="background:rgba(255,255,255,.08)">{icon("back", 20, "#fff", 2)}</div>
    {icon("cpu", 22, "#f2c230", 1.9)}
    <div style="display:flex;align-items:baseline;gap:10px"><span class="g">Maintenance</span><span class="gs">Group A · Delta DVP PLC</span></div>
    <div class="sp"></div>
    <div class="ready" style="background:rgba(242,194,48,.14);color:#f5d36b;border-color:rgba(242,194,48,.35)">{icon("unlock", 16, "#f5d36b", 2)}Unlocked · H. Jaber</div>
    <div style="font-size:12px;color:#8e9ab4;white-space:nowrap;line-height:1.2;text-align:right">Auto-lock in<br><b style="color:#fff;font-size:15px" class="num">04:32</b></div><div class="menu" style="background:var(--stop);width:auto;padding:0 12px;gap:6px;display:flex;align-items:center;font-weight:700;font-size:13px">{icon("lock", 16, "#fff", 2)}Lock</div>
  </div>
  <div class="mt">
    <div class="tabs"><span class="on">I/O status</span><span>Sensor test</span><span>Remote access</span><span>Carriage limits</span><span>Diagnostics</span></div>
    <div class="grid">
      <section class="pn io-pn">
        <div class="ph"><b>Inputs</b><span class="muted">X0–X17 · live</span><span class="pill go" style="margin-left:auto;height:20px;font-size:11px"><span class="dot"></span>Scan 10 ms</span></div>
        <div class="iog">{io(inputs, "in")}</div>
        <div class="ph" style="margin-top:10px"><b>Outputs</b><span class="muted">Y0–Y7 · relay board 1</span></div>
        <div class="iog">{io(outputs, "out")}</div>
        <div class="comm">
          <div><span class="eyebrow">Link</span><b>{icon("wifi", 14, "#16233f", 2)}Modbus · WiFi gateway</b></div>
          <div><span class="eyebrow">Signal</span><b>−58 dBm</b></div>
          <div><span class="eyebrow">Errors 24 h</span><b>0</b></div>
        </div>
      </section>
      <div class="col">
        <section class="pn lock">
          <div class="ph"><b>Remote access</b></div>
          <div class="lk">
            <div><div class="lt">Auto cycle &amp; API</div><div class="ls">PC, phone &amp; database requests</div></div>
            <div class="lkst"><span class="pill go" style="height:26px"><span class="dot"></span>Unlocked</span><span class="toggle lg on"></span></div>
          </div>
          <div class="note">{icon("shield", 16, "#16233f", 2)}Locks the auto cycle and API for maintenance. Screen and push buttons keep working.</div>
        </section>
        <section class="pn">
          <div class="ph"><b>Sensor test</b><span class="muted">walk through each aisle</span></div>
          <div class="sng">{"".join(sensors)}</div>
          <div class="tb"><span class="btn sm primary" style="height:36px;font-size:13.5px">{icon("test", 16, "#fff", 2)}Start test</span>
          <span class="muted" style="font-size:12px">3 / 10 passed · aisle 4: person</span></div>
        </section>
      </div>
    </div>
  </div>
</div>"""
    css = """
.mt{flex:1;padding:10px 16px 12px;min-height:0;display:flex;flex-direction:column;gap:10px}
.tabs{display:flex;gap:4px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:4px}
.tabs span{flex:1;height:30px;display:grid;place-items:center;border-radius:7px;font-size:13px;font-weight:600;color:var(--muted)}
.tabs span.on{background:var(--ink);color:#fff}
.grid{display:grid;grid-template-columns:392px 1fr;gap:10px;flex:1}
.pn{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.ph{display:flex;align-items:center;gap:8px;font-size:12px;margin-bottom:8px}.ph b{font-size:13.5px}
.iog{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.io{display:flex;align-items:center;gap:6px;height:28px;border:1px solid var(--line-2);border-radius:6px;padding:0 6px;background:var(--soft);min-width:0}
.io.on{background:#fff;border-color:var(--line)}
.io i{width:9px;height:9px;border-radius:50%;flex:none}
.io b{font-size:11px;font-family:var(--mono);font-weight:600;color:var(--ink)}
.io span{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.comm{display:grid;grid-template-columns:2fr 1fr 1fr;gap:8px;margin-top:12px;border-top:1px solid var(--line-2);padding-top:10px}
.comm .eyebrow{display:block;font-size:9.5px}.comm b{font-size:12px;white-space:nowrap;display:flex;align-items:center;gap:5px;margin-top:2px}
.col{display:flex;flex-direction:column;gap:10px}
.lk{display:flex;align-items:center;gap:12px;padding:0 0 8px}
.lt{font-weight:700;font-size:15px;white-space:nowrap}.hmi-bar .ready{white-space:nowrap}.ls{font-size:12px;color:var(--muted)}
.lkst{margin-left:auto;display:flex;align-items:center;gap:10px}
.note{display:flex;gap:8px;align-items:flex-start;font-size:11.5px;color:var(--ink-2);background:var(--accent-soft);border-radius:8px;padding:8px 10px;line-height:1.35}
.note svg{flex:none;margin-top:1px}
.sng{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.sn{height:36px;border:1px solid var(--line);border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--soft)}
.sn .sl{font-weight:700;font-size:14px;line-height:1.1}.sn .ss{font-size:9.5px;color:var(--faint);font-weight:600}
.sn.ok{background:var(--go-soft);border-color:#b7e0c6}.sn.ok .ss{color:var(--go-ink)}
.sn.occ{background:var(--sensor);border-color:#d9a91a;box-shadow:0 0 0 3px rgba(242,194,48,.25)}.sn.occ .ss{color:#5a4500}
.tb{display:flex;align-items:center;gap:12px;margin-top:10px}
"""
    return page("HMI Maintenance", body, 800, 480, css)
