# stranger-than-heaven

Fan field notes for **STRANGER THAN HEAVEN** (RGG Studio / SEGA, releasing 15 Jan 2027). Static site, 11 pages.

Live: https://stranger-than-heaven.395632882.workers.dev/

| Path | Target keyword | Content |
|---|---|---|
| `/` | stranger than heaven | hub: quick facts, what it is, screenshots, FAQ |
| `/release-date/` | stranger than heaven release date | date, prices, editions, pre-order bonus |
| `/story/` | stranger than heaven story | Makoto Daito, five eras/cities, cast |
| `/gameplay/` | stranger than heaven gameplay | combat, weapons, showman system |
| `/platforms/` | stranger than heaven platforms | PS5/Xbox/PC/Game Pass, Steam details |
| `/demo/` | stranger than heaven demo | prologue demo out now (PS5/Xbox), save transfer, Bamboo Bokuto |
| `/system-requirements/` | stranger than heaven system requirements | min/recommended PC specs |
| `/about/` `/contact/` `/privacy-policy/` `/terms/` | — | legal pages |

Data: Steam appdetails app 4260840 (steam_appdetails.json, fetched 18 Dec 2026) + SEGA press release 8 Jun 2026 + Xbox.com page.
Rebuild: `python build.py`. Deploy: GitHub repo stranger-than-heaven -> Cloudflare Workers auto-build.
Rules: pre-release — do not invent plot/characters/features; keep "as of 18 Dec 2026"; mark unconfirmed as unconfirmed.
