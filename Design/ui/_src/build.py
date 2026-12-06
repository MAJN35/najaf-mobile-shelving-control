"""Build + render all UI design screens.  python3 build.py [stem ...]"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import hmi, pc, phone, misc

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

SCREENS = {
    "hmi-group-a": (lambda: hmi.hmi_group_a("en"), 800, 480),
    "hmi-group-a-ar": (lambda: hmi.hmi_group_a("ar"), 800, 480),
    "hmi-maintenance": (lambda: hmi.hmi_maintenance(), 800, 480),
    "pc-dashboard": (lambda: pc.dashboard(), 1440, 900),
    "pc-autocycle": (lambda: pc.autocycle(), 1440, 900),
    "pc-eventlog": (lambda: pc.eventlog(), 1440, 900),
    "phone-control": (lambda: phone.control(), 390, 844),
    "phone-autocycle": (lambda: phone.autocycle(), 390, 844),
    "api-test-page": (lambda: pc.apipage(), 1440, 900),
    "architecture": (lambda: misc.architecture(), 1600, 900),
    "device-mockups": (lambda: misc.mockups(), 1600, 1000),
}


def render(stem, w, h):
    html = os.path.join(OUT, stem + ".html")
    png = os.path.join(OUT, stem + ".png")
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={w},{h}", "--virtual-time-budget=4000", f"--screenshot={png}",
                    "file://" + html], check=True, capture_output=True)
    print("rendered", stem)


if __name__ == "__main__":
    stems = sys.argv[1:] or list(SCREENS)
    for s in stems:
        fn, w, h = SCREENS[s]
        with open(os.path.join(OUT, s + ".html"), "w", encoding="utf-8") as f:
            f.write(fn())
        render(s, w, h)
