# airanis.org

The website of Airanis: plain HTML and CSS, no scripts, no cookies, nothing loaded
from third parties. Served by GitHub Pages.

- `index.html` (English), `fr/index.html` (French), `legal.html` (legal notice and privacy, French and English).
- `install-app.html`, `install-web.html`, `install-server.html` (and `fr/installer-*.html`): the install guides. `de/`, `es/`, `it/`: the same, written by `python3 tools/guides.py` from the English ones and `tools/guides/<lang>.json`; run it after any change (`--check` in doubt). `install-authelia.html`: sign-in and HTTPS, ready-made or added to what exists. `install/`: the Compose files
  and settings the server guide downloads; the guide shows a copy of them, keep both alike.
- `img/`: logo and illustrations. The `feature-*` screenshots come from the Android app's tests (ShotTest, SharingTest, PeoplePanelTest); `feature-chat-app-*` from an emulator. `tools/gen.py` regenerates the phone, architecture and `way-*` SVGs
  (`cd img && python3 ../tools/gen.py`).

Keep it that way: any script, font or image from another site would need the privacy section rewritten and,
for cookies or trackers, a consent banner.

Apache-2.0, see `LICENSE` and `NOTICE`. The licence grants no rights to the Airanis name or logo.
