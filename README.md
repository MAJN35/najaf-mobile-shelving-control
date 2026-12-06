# Mobile Shelving Control System — Najaf Museum

Catalogue, bilingual website and UI designs for upgrading a museum's motorised archive shelving.
The upgrade adds a new touch-screen interface, PC and Android phone control, an automatic aisle cycle and an HTTP/JSON API for the database program.
Every command goes through the same safety logic in the PLC.

## Contents

| Folder | What it is |
|---|---|
| [`Website/`](Website/) | Static website in English (`index.html`) and Arabic (`ar/index.html`, right-to-left). Includes an interactive demo of shelving Group A. No build step: open `Website/index.html` in a browser. |
| [`Catalogue/`](Catalogue/) | A4 product catalogue, 15 pages: [`Mobile-Shelving-Control-Catalogue.pdf`](Catalogue/Mobile-Shelving-Control-Catalogue.pdf) and its HTML source. |
| [`Design/`](Design/) | Shared design brief, UI design screens (`ui/`, HTML sources + PNG @2x, see `ui/INDEX.md`) and the project imagery (`generated/`). |

## Notes

- Photographs are AI-generated visualisations, not pictures of the installed site. UI screens are design concepts.
- Hardware costs shown are estimates.
- Fonts (Inter, Vazirmatn) load from Google Fonts; offline viewing falls back to system fonts.
- Rebuild the UI screens with `python3 Design/ui/_src/build.py` (needs Google Chrome).
