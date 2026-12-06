# Shared brief: Mobile Shelving Control System (Najaf museum project)

Source of truth for content: `Proposal/proposal-v6-full.html` (read it fully).
DO NOT use anything from the `Images/` folder (site photos/videos). Owner's instruction.
Do not reproduce the original Iranian supplier's names, logos, phone numbers or URLs. Do not use Delta's logo
(mentioning "Delta DVP PLC" / "Delta DOP HMI" as the hardware model in text is fine).

## The project in one paragraph
Upgrade of the motorised mobile (compact) archive shelving in a museum in Najaf (near the Holy Shrine of Imam Ali AS).
Existing Delta DVP PLCs, relays, aisle sensors and red/green push buttons are kept. Added: a redesigned touch-screen UI,
a PC + Android phone web control app, an automatic aisle cycle, and an HTTP/JSON API for the museum's database program.
Every command goes through the same PLC safety logic: no carriage ever moves into an aisle where a sensor sees a person.
Two engineers (PLC/HMI + Software), 12 working days on site, Arabic / Persian / English with RTL.

## Six features (use these names + numbers consistently)
1. Touch screen: open / stop with live view (arrows show moving carriages + direction; yellow light = aisle sensor active)
2. Red / green push buttons (green opens aisle beside it, red stops; every press shows on screen + PC)
3. PC and phone control program (all groups on one screen, event log with source: screen/button/PC/phone/auto/API)
4. Automatic aisle cycle (group, start aisle, minutes per aisle; waits if aisle occupied)
5. API for the database program (`/api/v1`, X-API-Key; endpoints listed in proposal section 5)
6. New user interface (top view of the shelving row, open aisle drawn as a real gap, AR/FA/EN, PIN-protected maintenance page)

Safety rules, architecture (group -> PLC -> Modbus gateway -> control box -> web/API), 3 connection options
(Wired ~$530, WiFi ~$440 recommended, Bluetooth ~$160), control box options, 2-week plan, deliverables and support:
all from the proposal. Groups: A (10 aisles, carriages AF..AN), B, C, D (D has 5 aisles); 4 groups assumed.
Do NOT put fees/pricing politics in marketing copy beyond the hardware option costs; no signature blocks.

## Visual identity (shared by catalogue + website)
- Colours: ink #1d232b, muted #5b6573, line #d9dee5, soft #f3f5f8, accent (teal) #0f6b5c, accent-soft #e3f1ee,
  warn/moving (orange) #e07a2f, sensor (yellow) #f2c230, stop (red) #c8372d, go (green) #2f9e5b, deep bg #0e1a1f.
- Type: Latin "Inter" (fallback -apple-system, Helvetica, Arial); Arabic/Persian "Vazirmatn" (fallback Tahoma).
  Load from Google Fonts on the website; catalogue may use the same via <link> (Chrome renders it to PDF).
- Tone: calm, precise, museum-grade; engineering credibility; generous white space; rounded 10-14px cards.
- Project wordmark (text only, no fake company): "Najaf Museum · Mobile Shelving Control" with a small
  geometric mark (stacked vertical bars with one gap = an open aisle) drawn in SVG.

## Shared assets (produced in stage 1)
- `Design/ui/` UI design screens, PNG @2x + their HTML sources. Filenames listed in `Design/ui/INDEX.md`.
- No web photos (cancelled). Imagery = `Design/generated/` + `Design/ui/` only.
Stage 2 agents copy what they need into their own `assets/` folder so each deliverable is self-contained.

## PRIMARY imagery: owner's AI-generated images (Nano Banana) in `Design/generated/`
These are the only photos for the catalogue and website (together with the UI screens in `Design/ui/`).
- `archive-hall-navy-corridor.jpg` (16:9) wide archive hall, navy columns, mobile shelving both sides. Hero image.
- `archive-corridor-portrait-dark.jpg` (9:16) dark dramatic corridor, warm floor light. Cover (portrait) image.
- `open-aisle-lit-symmetric.jpg` (16:9) one aisle open between carriages, lit floor = "open aisle" concept.
- `hmi-panel-on-shelving.jpg` (16:9) touch panel + green/red buttons on a carriage end. Features 1, 2, 6.
- `control-desk-overlooking-archive.jpg` (16:9) desk PC with control app, archive behind glass. Feature 3.
- `illustration-wireless-shelving-to-pc.jpg` (16:9) navy/gold isometric illustration, shelving -> WiFi -> PC/server. Architecture / connection options.
- `control-cabinet-plc-wifi-gateway.jpg` (1:1) DIN-rail cabinet with PLC + WiFi gateway. Hardware section.
- `archive-shelves-manuscripts-closeup.jpg` (1:1) archive boxes + antique leather books. "Why / what we protect".
- `icons-six-features-sheet.jpg` (1:1) 3x2 navy/gold icon sheet on white, same order as the six features
  (touch screen, push buttons, PC, auto cycle, database API, multilingual). Crop each icon out (python/PIL or sips) or redraw as SVG in the same style.
Generated images: label them as illustrative / "visualisation" in a small caption or footer note; don't claim they are the installed site.

## Brand palette update (matches generated images)
Marketing brand = navy + gold: navy #16233f, navy-deep #0d1628, gold #c49a45, gold-soft #f3e9d4, ivory #faf8f3.
Keep the functional status colours (orange moving, yellow sensor, red stop, green go) inside UI screens.
The teal from the proposal may be used sparingly in UI only, or replaced by navy/gold.

## Language requirement (owner's instruction)
The WEBSITE must be fully bilingual: Arabic and English, with a language switch (EN / عربي) on every page.
Arabic is right-to-left (dir="rtl", mirrored layout, Vazirmatn font), with natural, professional Arabic copy
(not word-for-word machine output). Both languages carry the same content.

## Tools available
Google Chrome at /Applications/Google Chrome.app (headless screenshots / print-to-PDF):
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=out.png --window-size=W,H --force-device-scale-factor=2 file:///abs/path.html
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --print-to-pdf=out.pdf file:///abs/path.html
ffmpeg, sips, python3, curl available. Paths contain spaces: always quote them.
