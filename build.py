# -*- coding: utf-8 -*-
"""Build the Stranger Than Heaven fan guide site.

Pages: / , /release-date/ , /story/ , /gameplay/ , /platforms/ ,
       /about/ , /contact/ , /privacy-policy/ , /terms/
Facts: Steam appdetails (appid 4260840, fetched 18 Dec 2026) + SEGA press releases
(8 June 2026 and Dec 2026) + Xbox.com game page. Screenshots via Steam CDN.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://stranger-than-heaven.395632882.workers.dev"
A = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4260840/"
S1 = A + "f65464e2f5e566b75133e70b66835eaa1426b346/ss_f65464e2f5e566b75133e70b66835eaa1426b346.1920x1080.jpg?t=1797356011"
S2 = A + "b5e06a575d1056516057e17f5480df5469025eab/ss_b5e06a575d1056516057e17f5480df5469025eab.1920x1080.jpg?t=1797356011"
S3 = A + "34f79225201d7b3101c919ff4f54f6b3a66d7997/ss_34f79225201d7b3101c919ff4f54f6b3a66d7997.1920x1080.jpg?t=1797356011"
S4 = A + "7bba5e7ff5f318e7e53aba322b45a4b47b69aecc/ss_7bba5e7ff5f318e7e53aba322b45a4b47b69aecc.1920x1080.jpg?t=1797356011"

CSS = r"""
:root{--bg:#100c09;--bg2:#15100c;--panel:#1a130d;--panel2:#211811;--line:#382a1f;--line2:#4c3a2b;--ink:#f0e7d6;--muted:#b7a78f;--dim:#85755f;--accent:#e2b34a;--accent2:#d4462e;--mono:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;--serif:Georgia,"Times New Roman","Songti SC",serif}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.68;font-size:16px;background-image:radial-gradient(circle at 80% -10%,rgba(226,179,74,.08),transparent 46%),linear-gradient(rgba(56,42,31,.25) 1px,transparent 1px);background-size:auto,100% 70px}
a{color:var(--accent)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px}
header.hud{position:sticky;top:0;z-index:50;background:rgba(16,12,9,.94);border-bottom:1px solid var(--line)}
header.hud .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:13px 22px;flex-wrap:wrap}
.brand{font-family:var(--serif);font-size:17px;letter-spacing:.06em;text-decoration:none;color:var(--ink);white-space:nowrap}
.brand b{color:var(--accent);font-weight:700}
.brand span{color:var(--dim);font-family:var(--mono);font-size:10px;letter-spacing:.18em;margin-left:6px}
nav.main a{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-decoration:none;margin-left:15px;padding-bottom:2px;border-bottom:1px solid transparent}
nav.main a:hover,nav.main a.on{color:var(--accent);border-bottom-color:var(--accent)}
.hero{position:relative;height:460px;overflow:hidden;border-bottom:1px solid var(--line)}
.hero img{width:100%;height:100%;object-fit:cover;display:block}
.hero .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(16,12,9,.2) 0%,rgba(16,12,9,.45) 40%,rgba(16,12,9,.97) 100%)}
.hero .htxt{position:absolute;left:0;right:0;bottom:0}
.hero .htxt .wrap{padding-bottom:26px}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--accent);text-transform:uppercase;margin-bottom:8px}
.hero h1{font-family:var(--serif);font-size:36px;line-height:1.22;letter-spacing:-.3px;max-width:860px;text-shadow:0 2px 20px rgba(0,0,0,.85);font-weight:700}
.hero p.lede{margin-top:10px;max-width:780px;color:#ddd0ba}
main{padding-bottom:20px}
.crumbs{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);padding:20px 0 0;text-transform:uppercase}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--accent)}
.pagehead{padding:10px 0 6px}
.pagehead h1{font-family:var(--serif);font-size:32px;line-height:1.22;letter-spacing:-.2px;margin-bottom:10px}
.lede{color:var(--muted);font-size:17px;max-width:780px}
section.blk{margin:36px 0}
h2{font-family:var(--serif);font-size:23px;letter-spacing:-.1px;color:var(--ink);margin-bottom:12px;display:flex;align-items:baseline;gap:10px;font-weight:700}
h2 .idx{font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--accent);font-weight:400}
h3{font-size:17px;margin:20px 0 6px;color:var(--ink)}
p{color:var(--muted);margin-bottom:12px}
p b,li b,td b{color:var(--ink)}
ul,ol{color:var(--muted);padding-left:20px;margin-bottom:12px}
li{margin-bottom:6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(146px,1fr));gap:8px;margin:22px 0 0}
.fact{background:var(--panel);border:1px solid var(--line);padding:13px 14px;position:relative}
.fact::before{content:"";position:absolute;left:0;top:0;width:3px;height:100%;background:var(--accent)}
.fact b{display:block;font-family:var(--serif);font-size:19px;color:var(--accent);line-height:1.3}
.fact span{font-size:12px;color:var(--dim);display:block;margin-top:2px}
.panel{background:var(--panel);border:1px solid var(--line);padding:18px 20px;margin:14px 0;position:relative}
.panel::before{content:"";position:absolute;left:-1px;top:-1px;width:10px;height:10px;border-left:2px solid var(--accent);border-top:2px solid var(--accent)}
.panel::after{content:"";position:absolute;right:-1px;bottom:-1px;width:10px;height:10px;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent)}
.note{border-left:3px solid var(--accent2);background:#1f120d;padding:11px 15px;font-size:14px;color:#ecd2c5;margin:14px 0}
.note b{color:#ffb39c}
table{width:100%;border-collapse:collapse;font-size:14.5px;margin:12px 0 18px;background:var(--panel)}
th,td{text-align:left;padding:9px 11px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:var(--dim);background:var(--panel2);font-weight:600;white-space:nowrap}
td:first-child{white-space:nowrap}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;margin-top:14px}
.card{display:block;text-decoration:none;background:var(--panel);border:1px solid var(--line);padding:16px 18px;transition:border-color .12s}
.card:hover{border-color:var(--accent)}
.card b{display:block;color:var(--accent);font-family:var(--serif);font-size:18px;margin-bottom:4px}
.card span{display:block;color:var(--muted);font-size:14px}
.card em{display:block;font-style:normal;color:var(--dim);font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;margin-top:8px;text-transform:uppercase}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:10px;margin-top:14px}
.gallery figure{background:var(--panel);border:1px solid var(--line)}
.gallery img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.gallery figcaption{font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;color:var(--dim);padding:8px 10px;text-transform:uppercase}
.btnrow{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.btn{display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);padding:10px 16px;text-decoration:none}
.btn:hover{background:var(--accent);color:#1a130d}
.btn.alt{color:var(--muted);border-color:var(--line2)}
.btn.alt:hover{background:var(--panel2);color:var(--ink)}
.src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;border:1px solid var(--line2);color:var(--dim);padding:1px 5px;white-space:nowrap;text-transform:uppercase}
details.faq{border-bottom:1px solid var(--line);padding:12px 0}
details.faq summary{cursor:pointer;color:var(--ink);font-weight:600;font-size:15.5px;list-style:none}
details.faq summary::before{content:"+ ";color:var(--accent);font-family:var(--mono)}
details.faq[open] summary::before{content:"− "}
details.faq p{margin:8px 0 0;font-size:14.5px}
.tci{display:flex;gap:14px;align-items:flex-start;border-bottom:1px dashed var(--line);padding:14px 0}
.tci .yr{font-family:var(--serif);font-size:26px;color:var(--accent);min-width:72px;line-height:1.1}
.tci b{display:block;color:var(--ink);font-size:16px}
.tci span{display:block;color:var(--muted);font-size:14.5px}
.legal{max-width:820px}
.legal h2{font-size:20px;margin:26px 0 8px}
.legal p,.legal li{font-size:15.5px}
.legal .updated{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);margin-bottom:18px;text-transform:uppercase}
.legal .box{background:var(--panel);border:1px solid var(--line);padding:14px 16px;margin:14px 0}
.legal-links a{color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:52px;padding:22px 0 40px;font-family:var(--mono);font-size:11.5px;color:var(--dim)}
footer p{margin-bottom:8px;font-size:11.5px;color:var(--dim)}
footer a{color:var(--muted)}
@media(max-width:720px){
  .hero{height:360px}
  .hero h1{font-size:26px}
  .pagehead h1{font-size:25px}
  header.hud .wrap{padding:10px 14px}
  nav.main a{margin-left:10px;font-size:10.5px}
  .wrap{padding:0 14px}
  td:first-child{white-space:normal}
}
"""

NAV = """<header class="hud">
  <div class="wrap">
    <a class="brand" href="/"><b>STRANGER THAN HEAVEN</b><span>FIELD NOTES</span></a>
    <nav class="main">
      <a href="/release-date/"$c1>Release</a>
      <a href="/story/"$c2>Story</a>
      <a href="/gameplay/"$c3>Gameplay</a>
      <a href="/platforms/"$c4>Platforms</a>
    </nav>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="wrap">
    <p>Unofficial fan guide for STRANGER THAN HEAVEN (RGG Studio / SEGA, 2027). Not affiliated with or endorsed by SEGA or Ryu Ga Gotoku Studio.</p>
    <p>Sources: <a href="https://store.steampowered.com/app/4260840/" rel="nofollow noopener" target="_blank">Steam store page</a> and appdetails API (app 4260840, fetched 18 Dec 2026); <a href="https://www.sega.co.jp/en//release/260608_3.html?category=1&amp;page=1&amp;year=2026" rel="nofollow noopener" target="_blank">SEGA press release, 8 June 2026</a>; <a href="https://www.xbox.com/en-US/games/stranger-than-heaven" rel="nofollow noopener" target="_blank">Xbox.com game page</a>. Screenshots belong to SEGA/RGG Studio and are shown via Steam's public CDN.</p>
    <p class="legal-links"><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a></p>
    <p>The game releases 15 January 2027; details can change before launch. Check the official site for final info.</p>
  </div>
</footer>"""


def page(slug, title, desc, body, active=""):
    nav = NAV
    for k in ["c1", "c2", "c3", "c4"]:
        nav = nav.replace("$" + k, ' class="on"' if k == active else "")
    canonical = BASE + ("/" if slug == "" else "/" + slug + "/")
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="ga4-id" content="G-JN0V3TZ1KW">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<style>
%s
</style>
</head>
<body>
%s
<main>
%s
</main>
%s
<script src="/cookie-consent.js" defer></script>
<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "81b2eb7f7a6e46daabc8df32cd8e8885"}'></script>
</body>
</html>
""" % (title, desc, canonical, CSS, nav, body, FOOTER)


def crumbs(label):
    return '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / %s</nav>' % label


def more(links):
    cards = "\n".join('<a class="card" href="%s"><b>%s</b><span>%s</span></a>' % (u, t, d) for (u, t, d) in links)
    return '<section class="blk"><h2><span class="idx">→</span> More field notes</h2><div class="cards">%s</div></section>' % cards


# ===========================================================================
# HOME
# ===========================================================================
home_body = """
<div class="hero">
  <img src="%s" alt="Stranger Than Heaven — a street confrontation in a retro Japanese town, Makoto Daito's crew facing rivals" fetchpriority="high">
  <div class="shade"></div>
  <div class="htxt">
    <div class="wrap">
      <div class="kicker">Fan Guide · Release 15 Jan 2027 · Updated 22 Dec 2026</div>
      <h1>Stranger Than Heaven — Release Date, Story, Gameplay &amp; Platforms</h1>
      <p class="lede">A fifty-year action-adventure saga from Ryu Ga Gotoku Studio (SEGA): one man, five eras of Japan, and a fight through 1915 Kokura to 1965 Shinjuku. Everything confirmed so far — story, cities, combat, showman systems, editions and platforms — in one place.</p>
    </div>
  </div>
</div>

<div class="wrap">

  <div class="facts">
    <div class="fact"><b>15 Jan 2027</b><span>Release date</span></div>
    <div class="fact"><b>PS5 · Xbox · PC</b><span>+ Xbox Cloud &amp; Game Pass</span></div>
    <div class="fact"><b>5 eras · 5 cities</b><span>1915–1965 Japan</span></div>
    <div class="fact"><b>¥298</b><span>Steam (China) standard; Deluxe ¥398</span></div>
    <div class="fact"><b>RGG Studio</b><span>Developer · SEGA publisher</span></div>
    <div class="fact"><b>1 player</b><span>Action, adventure, RPG</span></div>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>What is Stranger Than Heaven?</h2>
    <p><b>STRANGER THAN HEAVEN</b> is a single-player action-adventure game developed by <b>Ryu Ga Gotoku Studio</b> (the Like a Dragon / Yakuza team) and published by <b>SEGA</b>. It arrives <b>15 January 2027</b> on PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud Gaming and PC via Steam, and it is a day-one Xbox Game Pass title.</p>
    <p>The story begins in San Francisco, 1915. <b>Makoto Daito</b> — born to an American father and a Japanese mother — is orphaned and persecuted for his heritage, so he stows away on a ship bound for his mother's homeland. What follows spans fifty years and five cities of a Japan that may have existed in another life, from a foundry town in 1915 to the neon chaos of 1965 Shinjuku. The game's tagline: use extreme violence to survive, and musical talent to thrive as a showman.</p>
    <div class="note"><b>Pre-release page.</b> Facts here are from SEGA, Xbox and the Steam store as of 18 December 2026 — before launch. Anything not officially confirmed is left out; check the official site for final details.</div>
    <div class="note"><b>Demo out now (17 Dec 2026):</b> a free prologue demo is live on PS5 and Xbox Series X|S — it covers the opening in 1915 Kokura. Demo progress carries into the full game, and transferring a save unlocks the <b>Bamboo Bokuto</b> weapon. SEGA says the Steam demo arrives alongside the full game on 15 January 2027.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Field notes</h2>
    <div class="cards">
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>15 Jan 2027, standard and Deluxe prices, pre-order bonus, Collector's Edition.</span><em>release date · price</em></a>
      <a class="card" href="/story/"><b>Story &amp; the five eras</b><span>Makoto Daito's road, the five cities from 1915 to 1965, and the announced cast.</span><em>story · setting</em></a>
      <a class="card" href="/gameplay/"><b>Combat &amp; the showman</b><span>Left/right-hand combat, weapons, and the music-and-staging showman system.</span><em>gameplay</em></a>
      <a class="card" href="/platforms/"><b>Platforms &amp; Game Pass</b><span>Where to play, Game Pass day one, Steam languages and editions.</span><em>platforms</em></a>
      <a class="card" href="/demo/"><b>Free demo — out now</b><span>Prologue in 1915 Kokura on PS5 and Xbox; save carries over, Bamboo Bokuto bonus.</span><em>demo</em></a>
      <a class="card" href="/system-requirements/"><b>PC system requirements</b><span>Windows 11, 65 GB, min and recommended CPU/GPU for 1080p.</span><em>pc specs</em></a>
      <a class="card" href="/song/"><b>Theme song — out now</b><span>Snoop Dogg, Tori Kelly, Satoshi Fujihara and Ado; lyric video and credits.</span><em>music</em></a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Official screenshots</h2>
    <div class="gallery">
      <figure><img src="%s" alt="Stranger Than Heaven screenshot: Makoto Daito facing a group of rivals on a Japanese town street" loading="lazy"><figcaption>A street confrontation — STRANGER THAN HEAVEN</figcaption></figure>
      <figure><img src="%s" alt="Stranger Than Heaven screenshot: knife fight in falling snow with the game HUD visible" loading="lazy"><figcaption>Blade combat in the snow — STRANGER THAN HEAVEN</figcaption></figure>
      <figure><img src="%s" alt="Stranger Than Heaven official screenshot from the Steam store page" loading="lazy"><figcaption>Official screenshot — STRANGER THAN HEAVEN</figcaption></figure>
      <figure><img src="%s" alt="Stranger Than Heaven official screenshot from the Steam store page" loading="lazy"><figcaption>Official screenshot — STRANGER THAN HEAVEN</figcaption></figure>
    </div>
    <p style="margin-top:10px;font-size:12.5px;color:var(--dim)">Screenshots from the official Steam store page (RGG Studio / SEGA).</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Quick answers</h2>
    <details class="faq"><summary>When does Stranger Than Heaven come out?</summary><p>15 January 2027 on PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud Gaming and PC (Steam). It is included with Xbox Game Pass from day one.</p></details>
    <details class="faq"><summary>Who makes it?</summary><p>Ryu Ga Gotoku Studio (RGG Studio), the team behind the Like a Dragon / Yakuza series, published by SEGA.</p></details>
    <details class="faq"><summary>What platforms?</summary><p>PlayStation 5, Xbox Series X|S, Xbox on PC, Xbox Cloud Gaming and PC via Steam. <a href="/platforms/">Full details</a>.</p></details>
    <details class="faq"><summary>How much does it cost?</summary><p>On Steam (China) the standard edition is ¥298 and the Deluxe Edition ¥398. In Japan the physical standard is 8,990 yen (incl. tax). <a href="/release-date/">All editions</a>.</p></details>
    <details class="faq"><summary>Is it an RPG?</summary><p>The Steam page lists it under Action, Adventure and RPG. It is a single-player game with a fifty-year story across five eras.</p></details>
    <details class="faq"><summary>Is there a pre-order bonus?</summary><p>Yes — pre-ordering or pre-purchasing gets the in-game weapon <b>Dosu: Kagekiri</b>, unlocked as you progress through the story. Separately, SEGA is giving a <b>Steel-Core Crowbar</b> to anyone who creates a SEGA Account and links their platform (announced 22 December 2026).</p></details>
    <details class="faq"><summary>Is there a demo?</summary><p>Yes on console: the free prologue demo (1915 Kokura) launched 17 December 2026 on PS5 and Xbox Series X|S. Progress carries over into the full game and unlocks the <b>Bamboo Bokuto</b> weapon. The Steam demo arrives with the full game on 15 January 2027.</p></details>
  </section>

</div>
""" % (S1, S2, S3, S4, S1)

# ===========================================================================
# RELEASE DATE
# ===========================================================================
rel_body = """
<div class="wrap">
""" + crumbs("Release date") + """
  <div class="pagehead">
    <h1>Stranger Than Heaven Release Date, Price &amp; Editions</h1>
    <p class="lede">STRANGER THAN HEAVEN releases on 15 January 2027. Here is the confirmed date, the prices announced so far, what each edition includes, and the pre-order bonus — checked 18 December 2026.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>The basics</h2>
    <table>
      <tbody>
        <tr><td><b>Release date</b></td><td>15 January 2027 (Friday)</td></tr>
        <tr><td><b>Platforms</b></td><td>PS5 · Xbox Series X|S · Xbox on PC · Xbox Cloud Gaming · PC (Steam)</td></tr>
        <tr><td><b>Game Pass</b></td><td>Day one — playable with Xbox Game Pass on console, PC and Xbox Cloud</td></tr>
        <tr><td><b>Developer / publisher</b></td><td>Ryu Ga Gotoku Studio (RGG Studio) / SEGA</td></tr>
        <tr><td><b>Genre</b></td><td>Action, Adventure, RPG (Steam listing); Action-Adventure, 1 player</td></tr>
        <tr><td><b>Pre-order bonus</b></td><td>In-game weapon <b>Dosu: Kagekiri</b> (unlocks as you progress)</td></tr>
        <tr><td><b>Demo</b></td><td>Free prologue demo out now on PS5 and Xbox Series X|S (from 17 Dec 2026); Steam demo arrives with the full game on 15 Jan 2027</td></tr>
        <tr><td><b>Steam App ID</b></td><td>4260840</td></tr>
      </tbody>
    </table>
    <div class="btnrow">
      <a class="btn" href="https://store.steampowered.com/app/4260840/" rel="nofollow noopener" target="_blank">View on Steam →</a>
      <a class="btn alt" href="/platforms/">Platforms &amp; Game Pass</a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Editions and price</h2>
    <table>
      <thead><tr><th>Edition</th><th>Price announced</th><th>What's in it</th></tr></thead>
      <tbody>
        <tr><td><b>Standard</b></td><td>Steam (China) ¥298 · Japan 8,990 yen incl. tax · Taiwan 1,990 TWD / Hong Kong 468 HKD</td><td>Base game. Pre-order / pre-purchase adds the Dosu: Kagekiri weapon.</td></tr>
        <tr><td><b>Deluxe</b></td><td>Steam (China) ¥398 · Japan 10,900 yen · Taiwan 2,490 TWD / Hong Kong 608 HKD</td><td>Base game + Original Outfit (Makoto Daito), 4 Performers, 4 Weapons, 3 Stage Production Items, Promotional Poster, Record Player (in-game soundtrack), Electronic Camera. Standard owners can buy the Deluxe Upgrade later.</td></tr>
        <tr><td><b>Collector's Edition</b></td><td>Japan 18,000 yen incl. tax · Taiwan 3,590 TWD / Hong Kong 928 HKD</td><td>PS5 physical base game + Deluxe Upgrade DLC voucher + SteelBook + collector's box + vinyl record featuring the main theme “STRANGER THAN HEAVEN”. Limited supply.</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">Prices from SEGA's 8 June 2026 announcement and Steam (China) at the time of writing. Regional prices differ and can be changed — check your store page.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>What the pre-order bonus is</h2>
    <p>Pre-ordering or pre-purchasing any edition (physical or digital) gives the DLC weapon <b>Dosu: Kagekiri</b> — a short blade. SEGA says it unlocks as you advance through the game; it is not a separate mission or a gameplay skip.</p>
    <p>There is also a separate <b>SEGA Account reward</b>: create a SEGA Account and link your platform to receive the <b>Steel-Core Crowbar</b> in the game (announced 22 December 2026).</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Questions</h2>
    <details class="faq"><summary>Is Stranger Than Heaven on Game Pass at launch?</summary><p>Yes. Xbox says it is playable with Game Pass from day one, on console, Xbox on PC and Xbox Cloud Gaming.</p></details>
    <details class="faq"><summary>Is there a last-gen or Switch version?</summary><p>No version for PS4, Xbox One or Switch has been announced. The announced platforms are PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud and PC via Steam.</p></details>
    <details class="faq"><summary>Is it single-player only?</summary><p>Yes — the SEGA announcement lists 1 player.</p></details>
  </section>

""" + more([
    ("/story/", "Story & eras", "Makoto Daito and five cities, 1915–1965."),
    ("/gameplay/", "Gameplay", "Combat, weapons and the showman system."),
    ("/", "Home", "Everything confirmed so far."),
]) + """
</div>
"""

release_html = page(
    "release-date",
    "Stranger Than Heaven Release Date, Price & Editions",
    "STRANGER THAN HEAVEN releases 15 January 2027 on PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud and Steam — day one on Game Pass.",
    rel_body, active="c1",
)

# ===========================================================================
# STORY
# ===========================================================================
story_body = """
<div class="wrap">
""" + crumbs("Story") + """
  <div class="pagehead">
    <h1>Stranger Than Heaven Story &amp; Setting — Five Eras, Five Cities</h1>
    <p class="lede">A fifty-year saga of men with nowhere to go. Here is the setting as SEGA and RGG Studio describe it: who Makoto Daito is, how the story travels from 1915 to 1965, and the cast confirmed so far.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Makoto Daito — the boy on the ship</h2>
    <p>The story opens in <b>San Francisco, 1915</b>. Makoto Daito is born to an American father and a Japanese mother; in a time of harsh persecution he loses both parents and is left alone, rejected because of his Asian heritage. In desperation he sneaks aboard a mysterious ship in the dead of night and crosses the Pacific toward his mother's birthplace — if the United States won't accept him for who he is, maybe Japan will.</p>
    <p>SEGA's tagline for what follows: “Use extreme violence to survive, and musical talent to thrive as a showman across five cities and eras of modern Japan.” The story follows Makoto across fifty years of a version of Japan that may have existed in another life.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Five eras, five cities</h2>
    <div class="tci"><div class="yr">1915</div><div><b>Kokura, Fukuoka</b><span>Home of what was said to be one of the world's largest foundries — a smoke-scorched town full of hard-driven, fiery workers.</span></div></div>
    <div class="tci"><div class="yr">1929</div><div><b>Kure, Hiroshima</b><span>A port town dominated by Japan's largest naval arsenal and heavily influenced by yakuza organizations.</span></div></div>
    <div class="tci"><div class="yr">1943</div><div><b>Minami, Osaka</b><span>The biggest entertainment district in western Japan, set against the tension of a world at war.</span></div></div>
    <div class="tci"><div class="yr">1951</div><div><b>Atami, Shizuoka</b><span>A bustling seaside getaway synonymous with tourism in postwar Japan.</span></div></div>
    <div class="tci"><div class="yr">1965</div><div><b>Shinjuku, Tokyo</b><span>Japan's most iconic pleasure district — a city of swirling and unpredictable chaos.</span></div></div>
    <p style="font-size:12.5px;color:var(--dim);margin-top:10px">City and era descriptions paraphrased from SEGA / Steam.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>The announced cast</h2>
    <p>SEGA announced additional cast members alongside the game's trailers (the 8 June 2026 announcement listed the five below):</p>
    <table>
      <thead><tr><th>Name</th><th>What's announced</th></tr></thead>
      <tbody>
        <tr><td><b>Tupac Shakur</b></td><td>The late rapper and actor appears in the game. RGG Studio says it worked with Amaru Entertainment and referenced archival footage and photographs, building his character in CG without the use of AI.</td></tr>
        <tr><td><b>Takashi Ukaji</b></td><td>Announced as part of the cast.</td></tr>
        <tr><td><b>Yasukaze Motomiya</b></td><td>Announced as part of the cast.</td></tr>
        <tr><td><b>Takaya Kuroda</b></td><td>Announced as part of the cast.</td></tr>
        <tr><td><b>Kouhei Tsuji</b></td><td>Announced as part of the cast.</td></tr>
      </tbody>
    </table>
    <div class="note">No detailed plot beyond the setup above has been confirmed. Anything about endings, twists or unannounced characters would be guesswork, so it is not included here.</div>
  </section>

""" + more([
    ("/gameplay/", "Gameplay", "Combat, weapons and the showman system."),
    ("/release-date/", "Release date & editions", "Prices, editions and the pre-order bonus."),
    ("/platforms/", "Platforms", "Where to play and Game Pass."),
]) + """
</div>
"""

story_html = page(
    "story",
    "Stranger Than Heaven Story — Five Eras, Five Cities",
    "Stranger Than Heaven's story: Makoto Daito, born in San Francisco 1915, stows away to Japan — five eras, five cities, and the cast.",
    story_body, active="c2",
)

# ===========================================================================
# GAMEPLAY
# ===========================================================================
gameplay_body = """
<div class="wrap">
""" + crumbs("Gameplay") + """
  <div class="pagehead">
    <h1>Stranger Than Heaven Gameplay — Combat, Weapons &amp; the Showman</h1>
    <p class="lede">Two sides to the game, matching its tagline: extreme violence to survive, and musical talent to thrive. Here is how RGG Studio describes both, based on the official Steam page.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Combat — you become Makoto, not just control him</h2>
    <p>The fighting system is framed as “the most creative, intuitive, and extreme violence.” You don't just command Makoto Daito: you move his <b>left and right sides independently</b> as you attack, defend and force your way through.</p>
    <ul>
      <li><b>Strings and follow-ups:</b> follow a jab with a crushing blow; send enemies flying with a charged attack.</li>
      <li><b>Grapples:</b> tackle staggering enemies, pin them to the ground and unleash a flurry of punches.</li>
      <li><b>Defence:</b> block enemy strikes with one hand and instantly counter with the other — reading moves and creating openings is key.</li>
      <li><b>Weapons:</b> knives, hammers, katanas and more; you master and enhance a wide range as you fight through era after era.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>The showman — music, scouting and staging</h2>
    <p>Early in the story, Makoto's guide and mentor discovers his hidden talent for music. Before long he is not only singing but stepping into the role of a <b>showman</b>, producing acts throughout Japan.</p>
    <ul>
      <li><b>Scout talent:</b> gather rumours from the streets and use them to find skilled singers and performers.</li>
      <li><b>Collect sounds:</b> roam the town collecting every sound you can — a swish of a broom, a snoring neighbour, passing trains, distant animal cries, even the grunts and growls of enemies you fight.</li>
      <li><b>Craft tracks:</b> combine those sounds to make original music for the nation to hear.</li>
      <li><b>Put on the show:</b> choose the setlist, arrange the band, assign the cast and design the production — from lighting colours to staging.</li>
    </ul>
    <p>The game frames the result as Makoto's rags-to-riches rise to success as a master showman as he tours the country.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Structure and genre</h2>
    <p>The entire story spans <b>fifty years</b> and <b>five cities</b> across five eras (1915 Kokura → 1929 Kure → 1943 Minami → 1951 Atami → 1965 Shinjuku). The Steam page lists the game under Action, Adventure and RPG; SEGA lists it as a single-player action-adventure.</p>
  </section>

  <div class="note"><b>Not published yet:</b> RGG Studio has not released a full move list, skill tree, or detailed systems breakdown. This page only covers what the official description and announcements say.</div>

""" + more([
    ("/story/", "Story & the five eras", "Who Makoto is and where the story goes."),
    ("/release-date/", "Release date & editions", "15 Jan 2027, prices and bonuses."),
    ("/platforms/", "Platforms & Game Pass", "Where to play."),
]) + """
</div>
"""

gameplay_html = page(
    "gameplay",
    "Stranger Than Heaven Gameplay — Combat & the Showman",
    "How Stranger Than Heaven plays: left/right-hand combat, weapons, and the showman system — collect sounds, make music, stage shows.",
    gameplay_body, active="c3",
)

# ===========================================================================
# PLATFORMS
# ===========================================================================
plat_body = """
<div class="wrap">
""" + crumbs("Platforms") + """
  <div class="pagehead">
    <h1>Stranger Than Heaven Platforms, Game Pass &amp; Steam Details</h1>
    <p class="lede">Where STRANGER THAN HEAVEN launches, what Game Pass gets you, and the Steam listing details (languages, features). Checked 18 December 2026.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Where to play</h2>
    <table>
      <thead><tr><th>Platform</th><th>Status</th><th>Notes</th></tr></thead>
      <tbody>
        <tr><td><b>PlayStation 5</b></td><td>Announced</td><td>Physical standard and the PS5 physical Collector's Edition exist; Deluxe is digital.</td></tr>
        <tr><td><b>Xbox Series X|S</b></td><td>Announced</td><td>Optimised for Xbox Series X|S; included with Game Pass at launch.</td></tr>
        <tr><td><b>Xbox on PC</b></td><td>Announced</td><td>Windows PC via the Xbox app; included with Xbox Game Pass.</td></tr>
        <tr><td><b>Xbox Cloud Gaming</b></td><td>Announced</td><td>Streamable with Game Pass.</td></tr>
        <tr><td><b>PC (Steam)</b></td><td>Announced</td><td>Windows. Store lists English, Japanese and more languages with full audio; app 4260840.</td></tr>
        <tr><td><b>Xbox Game Pass</b></td><td>Day one</td><td>Playable at launch on console, PC and cloud.</td></tr>
      </tbody>
    </table>
    <div class="note"><b>Not announced:</b> no PS4, Xbox One (outside the Xbox listing's generic text), or Nintendo Switch version has been announced. Check the official site before buying.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Xbox Play Anywhere</h2>
    <p>The Xbox page says the game supports <b>Xbox Play Anywhere</b>: buy it once and play on Xbox console and PC for no extra cost.</p>
  </section>

    <section class="blk">
    <h2><span class="idx">03</span>Free prologue demo &amp; PC requirements</h2>
    <p><b>Demo (17 Dec 2026):</b> a free prologue demo is live on PS5 and Xbox Series X|S, covering the opening in 1915 Kokura. Demo progress carries into the full game, and a transferred save unlocks the <b>Bamboo Bokuto</b> weapon. The Steam demo opens alongside the full game on 15 January 2027.</p>
    <table>
      <thead><tr><th>PC (Steam)</th><th>Minimum</th><th>Recommended</th></tr></thead>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows 11 (64-bit)</td><td>Windows 11 (64-bit)</td></tr>
        <tr><td><b>CPU</b></td><td>Intel Core i5-8400 2.8GHz / AMD Ryzen 5 2500X 3.6GHz</td><td>Intel Core i7-8700K 3.7GHz / AMD Ryzen 5 3600 3.6GHz</td></tr>
        <tr><td><b>RAM</b></td><td>10 GB</td><td>16 GB</td></tr>
        <tr><td><b>GPU</b></td><td>NVIDIA RTX 2060 6GB / AMD RX 5600 XT 6GB / Intel Arc A580 8GB</td><td>NVIDIA RTX 4070 12GB / AMD RX 6700 XT 12GB / Intel Arc B580 12GB</td></tr>
        <tr><td><b>DirectX / storage</b></td><td>DirectX 12 · 65 GB</td><td>DirectX 12 · 65 GB</td></tr>
        <tr><td><b>Target</b></td><td>Low 1080p @ 40 FPS with upscaler</td><td>High 1080p @ 60 FPS without upscaler</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">From the Steam store page, checked 18 December 2026. Requires AVX2 / SSE4.2 CPU support.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Steam listing details</h2>
    <table>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows (Steam listing at the time of writing)</td></tr>
        <tr><td><b>Genre tags</b></td><td>Action, Adventure, RPG</td></tr>
        <tr><td><b>Categories</b></td><td>Single-player · full controller support · adjustable difficulty · adjustable text size · colour alternatives · subtitle options · custom volume controls</td></tr>
        <tr><td><b>Languages</b></td><td>English, French, Italian, German, Spanish (Spain), Japanese, Korean, Polish, Portuguese (Brazil), Russian, Simplified Chinese, Spanish (Latin America), Traditional Chinese</td></tr>
        <tr><td><b>Full audio</b></td><td>English, Japanese, Simplified Chinese, Traditional Chinese (as marked on the Steam page at the time of writing)</td></tr>
        <tr><td><b>Price (Steam China)</b></td><td>¥298 standard · ¥398 Deluxe</td></tr>
        <tr><td><b>Release date</b></td><td>15 January 2027</td></tr>
      </tbody>
    </table>
    <div class="btnrow">
      <a class="btn" href="https://store.steampowered.com/app/4260840/" rel="nofollow noopener" target="_blank">View on Steam →</a>
      <a class="btn alt" href="/release-date/">Editions &amp; prices</a>
    </div>
  </section>

""" + more([
    ("/release-date/", "Release date & editions", "15 January 2027, prices and bonuses."),
    ("/gameplay/", "Gameplay", "Combat and showman systems."),
    ("/story/", "Story", "Five eras, five cities."),
]) + """
</div>
"""

platforms_html = page(
    "platforms",
    "Stranger Than Heaven Platforms, Game Pass & PC Specs",
    "Stranger Than Heaven platforms: PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud and Steam — Game Pass day one, demo and PC requirements.",
    plat_body, active="c4",
)

# ===========================================================================
# LEGAL PAGES
# ===========================================================================
EMAIL = "a395632882@gmail.com"
UPD = "18 December 2026"

about_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / About</nav>
  <h1>About Stranger Than Heaven Field Notes</h1>
  <p class="updated">Last updated: %s</p>
  <p><b>Stranger Than Heaven Field Notes</b> is an unofficial fan guide to <b>STRANGER THAN HEAVEN</b>, the action-adventure game developed by Ryu Ga Gotoku Studio and published by SEGA, releasing 15 January 2027.</p>
  <h2>What is on this site</h2>
  <ul>
    <li>Release date, editions, prices and the pre-order bonus.</li>
    <li>The story and setting: Makoto Daito, five eras and five cities, and the announced cast.</li>
    <li>Gameplay as described officially: combat, weapons and the showman systems.</li>
    <li>Platforms, Game Pass and Steam listing details.</li>
  </ul>
  <h2>Where the information comes from</h2>
  <p>The game's Steam store page and public appdetails data (app 4260840), SEGA press releases, and the Xbox.com game page. Screenshots belong to SEGA / RGG Studio and are shown via Steam's public CDN. Details are a snapshot of 18 December 2026 and may change before launch.</p>
  <h2>Who runs this site</h2>
  <p>An independent fan project. Not affiliated with, sponsored by or endorsed by SEGA, Ryu Ga Gotoku Studio or Microsoft/Xbox. All names and images belong to their respective owners.</p>
</div>""" % UPD

contact_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / Contact</nav>
  <h1>Contact</h1>
  <p class="updated">Last updated: %s</p>
  <p>Email is the best way to reach the site:</p>
  <div class="box"><b>Email:</b> <a href="mailto:%s">%s</a></div>
  <h2>Corrections</h2>
  <p>If a date, price, platform or detail is wrong or has changed, send the page URL, what should change and a public source. Corrections with a source are handled first.</p>
  <h2>Copyright and removal requests</h2>
  <p>Screenshots on this site come from the game's public Steam store page and belong to SEGA / RGG Studio. Rights holders can email the address above and any request will be handled promptly.</p>
  <h2>Game support</h2>
  <p>This is a fan site and cannot help with purchases, refunds or bugs. Use SEGA / Steam / Xbox support for those.</p>
</div>""" % (UPD, EMAIL, EMAIL)

privacy_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / Privacy Policy</nav>
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated: %s</p>
  <p>This Privacy Policy explains how information is handled when you use Stranger Than Heaven Field Notes at <a href="/">stranger-than-heaven.395632882.workers.dev</a> (the "Site"). By using the Site you agree to this policy.</p>
  <h2>1. What we collect</h2>
  <p><b>We do not require an account and do not ask for your name or email address.</b> Reading pages and following links happen in your browser. Our hosting provider (Cloudflare) processes standard technical data such as IP address, browser user agent, requested URL and timestamp in server logs for security, abuse prevention and aggregate traffic measurement.</p>
  <h2>2. Cookies</h2>
  <p>We do not set first-party cookies for accounts or tracking. Cloudflare may set strictly necessary security cookies to keep the Site safe.</p>
  <p>We also use Cloudflare Web Analytics, a cookieless measurement service that does not set cookies or collect personal identifiers; it reports aggregate visits, page views and performance.</p>
  <h2>3. Analytics and advertising</h2>
  <p>With your consent, the Site may use <b>Google Analytics</b> to measure traffic. The Site is free to use and may be supported by advertising; third-party vendors, including <b>Google</b>, use cookies to serve ads based on a user's prior visits to this website or other websites.</p>
  <ul>
    <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this Site and/or other sites on the Internet.</li>
    <li>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a>.</li>
    <li>You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a> or <a href="https://www.youronlinechoices.eu/" rel="nofollow noopener" target="_blank">youronlinechoices.eu</a> (EEA).</li>
    <li>Where required by law (EEA/UK), a consent prompt is shown before non-essential cookies are used; you can change your choice at any time via "Cookie settings" in the footer.</li>
  </ul>
  <h2>4. Links to other sites</h2>
  <p>The Site links to Steam, SEGA and other third parties. We are not responsible for their content or privacy practices; their own policies apply.</p>
  <h2>5. Your rights</h2>
  <p>Depending on where you live, you may have rights to access, correct or delete personal data held about you (for example under GDPR or the CCPA). We do not sell personal information. We hold no accounts or profiles; to make a request email <a href="mailto:%s">%s</a>.</p>
  <h2>6. Children</h2>
  <p>The Site is a general-audience information resource and is not directed at children under 13 (or under 16 in the EEA/UK). We do not knowingly collect personal information from children.</p>
  <h2>7. Changes to this policy</h2>
  <p>We may update this policy; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>8. Contact</h2>
  <p>Questions about this policy: <a href="mailto:%s">%s</a>.</p>
</div>""" % (UPD, EMAIL, EMAIL, EMAIL, EMAIL)

terms_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / Terms</nav>
  <h1>Terms of Use</h1>
  <p class="updated">Last updated: %s</p>
  <h2>1. Acceptance</h2>
  <p>By using Stranger Than Heaven Field Notes (the "Site") you agree to these Terms. If you do not agree, do not use the Site.</p>
  <h2>2. Independent fan site</h2>
  <p>The Site is an unofficial fan guide to STRANGER THAN HEAVEN. It is not affiliated with, sponsored by or endorsed by SEGA, Ryu Ga Gotoku Studio or Microsoft/Xbox. All game names, marks, images and screenshots remain the property of their respective owners.</p>
  <h2>3. Information only, no warranty</h2>
  <p>Details are compiled from public announcements and the Steam store page and reflect the date shown. The game is not yet released; prices, dates and features can change. The Site is provided "as is" without warranties of any kind. Verify on the official store pages before making a purchase.</p>
  <h2>4. Acceptable use</h2>
  <ul>
    <li>You may use the Site for personal reference and link to its pages.</li>
    <li>You may not scrape it at scale, overload it, or attempt to disrupt it.</li>
    <li>You may not present the Site as an official SEGA or RGG Studio resource.</li>
  </ul>
  <h2>5. Third-party links and advertising</h2>
  <p>The Site links to third-party sites and may display third-party advertising. We are not responsible for third-party content or privacy practices. See the <a href="/privacy-policy/">Privacy Policy</a>.</p>
  <h2>6. Intellectual property</h2>
  <p>The Site design, layout and original text belong to the site operator. Third-party names, marks and images remain their owners'. You may quote short excerpts with a link back.</p>
  <h2>7. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, the site operator is not liable for any loss or damage arising from use of, or reliance on, the Site.</p>
  <h2>8. Changes</h2>
  <p>We may update these Terms; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>9. Contact</h2>
  <p>Questions about these Terms: <a href="mailto:%s">%s</a>.</p>
</div>""" % (UPD, EMAIL, EMAIL)

about_html = page("about", "About — Stranger Than Heaven Field Notes", "About Stranger Than Heaven Field Notes: an unofficial fan guide to the 2027 RGG Studio / SEGA action-adventure, its sources and disclaimer.", about_body)
contact_html = page("contact", "Contact — Stranger Than Heaven Field Notes", "Contact Stranger Than Heaven Field Notes: corrections and copyright requests.", contact_body)
privacy_html = page("privacy-policy", "Privacy Policy — Stranger Than Heaven Field Notes", "Privacy Policy for Stranger Than Heaven Field Notes: no accounts, server logs, Google Analytics/ads disclosures.", privacy_body)
terms_html = page("terms", "Terms of Use — Stranger Than Heaven Field Notes", "Terms of Use for Stranger Than Heaven Field Notes: independent fan site, information only, acceptable use and liability.", terms_body)

# ===========================================================================
# WRITE FILES
# ===========================================================================
demo_body = """
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / Demo</nav>
  <div class="pagehead">
    <h1>Stranger Than Heaven Demo — Free Prologue (Out Now)</h1>
    <p class="lede">A free prologue demo for STRANGER THAN HEAVEN launched on 17 December 2026 on PS5 and Xbox Series X|S. Here is what it covers, how the save transfer works, and when PC players get one.</p>
  </div>

  <div class="note"><b>Short answer:</b> the demo is out now on PS5 and Xbox Series X|S and covers the opening in 1915 Kokura. Progress carries into the full game, and a transferred save unlocks the <b>Bamboo Bokuto</b> weapon. On Steam, the demo arrives alongside the full game on 15 January 2027.</div>

  <section class="blk">
    <h2><span class="idx">01</span>Demo at a glance</h2>
    <table>
      <tbody>
        <tr><td><b>Released</b></td><td>17 December 2026 (after the Special Show)</td></tr>
        <tr><td><b>Platforms</b></td><td>PlayStation 5, Xbox Series X|S — Steam demo with the full game on 15 January 2027</td></tr>
        <tr><td><b>Price</b></td><td>Free</td></tr>
        <tr><td><b>Content</b></td><td>Prologue opening in 1915 Kokura, plus a selection of side activities</td></tr>
        <tr><td><b>Save transfer</b></td><td>Yes — carry demo progress into the full game</td></tr>
        <tr><td><b>Bonus</b></td><td>Bamboo Bokuto weapon for demo players</td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>What is in the demo</h2>
    <p>The prologue takes place in <b>Kokura, Fukuoka, in 1915</b> — the foundry town where the fifty-year story begins. It lets you try the opening stretch: explore the area, get a feel for the left/right-hand combat system, and sample some side activities before the full release.</p>
    <p>The demo does not cover the later eras — the story moves on to 1929 Kure, 1943 Minami, 1951 Atami and 1965 Shinjuku in the full game (15 January 2027).</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Save transfer &amp; the Bamboo Bokuto</h2>
    <p>SEGA says progress made in the demo can be carried over to the full game. Players who transfer a save also receive the <b>Bamboo Bokuto</b> weapon in the full game.</p>
    <p style="font-size:13px;color:var(--dim)">Use the same platform or storefront where you plan to continue — the official pages describe a transfer from demo to full version without promising cross-platform transfer.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>How to get it</h2>
    <ul>
      <li><b>PS5</b> — PlayStation Store: search “STRANGER THAN HEAVEN” and download the demo.</li>
      <li><b>Xbox Series X|S</b> — Microsoft Store: same search; the demo is a separate free download.</li>
      <li><b>Steam (PC)</b> — no demo yet; SEGA says the Steam demo arrives with the full game on 15 January 2027.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">05</span>Questions</h2>
    <details class="faq"><summary>Is the Stranger Than Heaven demo free?</summary><p>Yes — it is a free prologue demo.</p></details>
    <details class="faq"><summary>Is there a demo on Steam?</summary><p>Not yet. The console demo (PS5, Xbox Series X|S) is out now; the Steam demo is planned for 15 January 2027, alongside the full game.</p></details>
    <details class="faq"><summary>Does demo progress carry over?</summary><p>Yes. SEGA says demo progress can be carried into the full game, and transferring a save unlocks the Bamboo Bokuto weapon.</p></details>
    <details class="faq"><summary>When is the full game out?</summary><p>15 January 2027 on PS5, Xbox Series X|S, Xbox on PC, Xbox Cloud Gaming and Steam, day one on Xbox Game Pass. See <a href="/release-date/">release date &amp; editions</a>.</p></details>
  </section>

  <section class="blk">
    <h2><span class="idx">→</span> More field notes</h2>
    <div class="cards">
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>15 Jan 2027, prices, pre-order bonus, Collector's Edition.</span></a>
      <a class="card" href="/platforms/"><b>Platforms &amp; Game Pass</b><span>Where to play, Game Pass day one, PC specs.</span></a>
      <a class="card" href="/system-requirements/"><b>PC system requirements</b><span>Minimum and recommended specs for 1080p.</span></a>
    </div>
  </section>
</div>
"""
demo_html = page("demo", "Stranger Than Heaven Demo — Prologue Out Now (PS5, Xbox)", "Free Stranger Than Heaven prologue demo out now on PS5 and Xbox Series X|S (17 Dec 2026): what it covers, save transfer, Bamboo Bokuto bonus and Steam plans.", demo_body)

sysreq_body = """
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / System requirements</nav>
  <div class="pagehead">
    <h1>Stranger Than Heaven PC System Requirements</h1>
    <p class="lede">The Steam store lists Windows 11, 65 GB of storage and modest 1080p targets. Here are the official minimum and recommended specs, checked 19 December 2026.</p>
  </div>

  <div class="note"><b>Short answer:</b> minimum is an Intel Core i5-8400 / Ryzen 5 2500X, 10 GB RAM and an RTX 2060 / RX 5600 XT / Arc A580 8GB for <b>Low 1080p at 40 FPS with upscaling</b>. Recommended: i7-8700K / Ryzen 5 3600, 16 GB RAM and an RTX 4070 / RX 6700 XT / Arc B580 12GB for <b>High 1080p at 60 FPS without upscaling</b>.</div>

  <section class="blk">
    <h2><span class="idx">01</span>Minimum vs recommended</h2>
    <table>
      <thead><tr><th>PC (Steam)</th><th>Minimum</th><th>Recommended</th></tr></thead>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows 11 (64-bit)</td><td>Windows 11 (64-bit)</td></tr>
        <tr><td><b>CPU</b></td><td>Intel Core i5-8400 2.8GHz / AMD Ryzen 5 2500X 3.6GHz</td><td>Intel Core i7-8700K 3.7GHz / AMD Ryzen 5 3600 3.6GHz</td></tr>
        <tr><td><b>RAM</b></td><td>10 GB</td><td>16 GB</td></tr>
        <tr><td><b>GPU</b></td><td>NVIDIA RTX 2060 6GB / AMD RX 5600 XT 6GB / Intel Arc A580 8GB</td><td>NVIDIA RTX 4070 12GB / AMD RX 6700 XT 12GB / Intel Arc B580 12GB</td></tr>
        <tr><td><b>DirectX</b></td><td>Version 12</td><td>Version 12</td></tr>
        <tr><td><b>Storage</b></td><td>65 GB available space</td><td>65 GB available space</td></tr>
        <tr><td><b>Target</b></td><td>Low 1080p @ 40 FPS with upscaler</td><td>High 1080p @ 60 FPS without upscaler</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">From the game's Steam store page, checked 19 December 2026. Requires a CPU with AVX2 and SSE4.2 support.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>What to know before buying</h2>
    <ul>
      <li><b>Windows 11 only</b> on the store listing — Windows 10 is not listed.</li>
      <li><b>65 GB</b> of space for both tiers.</li>
      <li><b>Intel Arc</b> cards are listed (A580 minimum, B580 recommended).</li>
      <li>The PC demo is not out yet — SEGA says the Steam demo comes with the full game on 15 January 2027.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Questions</h2>
    <details class="faq"><summary>Can I run it on Windows 10?</summary><p>The Steam listing requires Windows 11 (64-bit). Windows 10 is not listed.</p></details>
    <details class="faq"><summary>How much storage does it need?</summary><p>65 GB of available space for both minimum and recommended.</p></details>
    <details class="faq"><summary>Is there a PC demo?</summary><p>Not yet — the prologue demo is on PS5 and Xbox Series X|S. The Steam demo arrives with the full game on 15 January 2027.</p></details>
  </section>

  <section class="blk">
    <h2><span class="idx">→</span> More field notes</h2>
    <div class="cards">
      <a class="card" href="/platforms/"><b>Platforms &amp; Game Pass</b><span>Where to play, Game Pass day one, Steam details.</span></a>
      <a class="card" href="/demo/"><b>Free demo</b><span>Prologue out now on PS5 and Xbox; Steam demo at launch.</span></a>
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>15 Jan 2027, prices and pre-order bonus.</span></a>
    </div>
  </section>
</div>
"""
sysreq_html = page("system-requirements", "Stranger Than Heaven PC System Requirements", "Stranger Than Heaven PC specs: Windows 11, 65 GB, minimum i5-8400 / RTX 2060 / 10 GB RAM; recommended i7-8700K / RTX 4070 / 16 GB for 1080p 60 FPS.", sysreq_body)

song_body = """
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Stranger Than Heaven Field Notes</a> / Theme song</nav>
  <div class="pagehead">
    <h1>Stranger Than Heaven Theme Song — Singers, Credits &amp; Where to Listen</h1>
    <p class="lede">The main theme is called “STRANGER THAN HEAVEN” and arrived on 17 December 2026, sung by Snoop Dogg, Tori Kelly, Satoshi Fujihara and Ado — four artists who also appear as characters in the game.</p>
  </div>

  <div class="note"><b>Short answer:</b> “STRANGER THAN HEAVEN” (the same name as the game) is out now on major streaming services via 10K Projects, with an official lyric video on YouTube. Singers: <b>Snoop Dogg, Tori Kelly, Satoshi Fujihara (Official HIGE DANDism) and Ado</b>.</div>

  <section class="blk">
    <h2><span class="idx">01</span>Song at a glance</h2>
    <table>
      <tbody>
        <tr><td><b>Title</b></td><td>STRANGER THAN HEAVEN (main theme)</td></tr>
        <tr><td><b>Released</b></td><td>17 December 2026</td></tr>
        <tr><td><b>Singers</b></td><td>Snoop Dogg · Tori Kelly · Satoshi Fujihara (Official HIGE DANDism) · Ado</td></tr>
        <tr><td><b>Writers</b></td><td>Satoshi Fujihara, Jamil Kazmi, Pete Nappi, Michael Pollack, Amanda “kiddo” Ibanez, Calvin Cordozar Broadus Jr. (Snoop Dogg), Tori Kelly</td></tr>
        <tr><td><b>Produced / mixed</b></td><td>Produced by Pete Nappi and Jamil Kazmi · mixed by Derek “MixedByAli” Ali</td></tr>
        <tr><td><b>Release</b></td><td>Major streaming services via 10K Projects; official lyric video on YouTube</td></tr>
        <tr><td><b>Vinyl</b></td><td>Included in the physical Collector's Edition (12-inch vinyl with the main theme)</td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Who sings — and who they play in the game</h2>
    <p>All four vocalists also appear as characters in STRANGER THAN HEAVEN:</p>
    <table>
      <thead><tr><th>Artist</th><th>In-game character</th></tr></thead>
      <tbody>
        <tr><td><b>Snoop Dogg</b></td><td>Orpheus — the merchant who spots Makoto's musical talent</td></tr>
        <tr><td><b>Ado</b></td><td>Keiko Shirai — an Osaka diva</td></tr>
        <tr><td><b>Satoshi Fujihara</b> (Official HIGE DANDism)</td><td>Takashi — a pianist close to Makoto</td></tr>
        <tr><td><b>Tori Kelly</b></td><td>Suzy Day — a singer chasing a stage career</td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Where to listen &amp; watch</h2>
    <ul>
      <li><b>Streaming:</b> search “STRANGER THAN HEAVEN” on your streaming service; the single is released via 10K Projects.</li>
      <li><b>Lyric video:</b> the official lyric MV is on YouTube (released 17 December 2026) — lyrics are shown there, so we don't reproduce them here. <a href="https://www.youtube.com/watch?v=U38-9iHDxKo" rel="nofollow noopener" target="_blank">Watch the official lyric video</a>.</li>
      <li><b>Collector's Edition:</b> the PS5 / Xbox Series X|S physical Collector's Edition includes a 12-inch vinyl featuring the main theme.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Music in the game</h2>
    <p>Music isn't just a trailer track: in STRANGER THAN HEAVEN, Makoto Daito becomes a showman — collecting sounds around the city, crafting tracks, arranging bands and staging shows across five eras (1915–1965). See <a href="/gameplay/">gameplay</a> for the showman systems.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">05</span>Questions</h2>
    <details class="faq"><summary>What is the Stranger Than Heaven theme song called?</summary><p>“STRANGER THAN HEAVEN” — the same title as the game. It was released on 17 December 2026.</p></details>
    <details class="faq"><summary>Who sings it?</summary><p>Snoop Dogg, Tori Kelly, Satoshi Fujihara (Official HIGE DANDism) and Ado.</p></details>
    <details class="faq"><summary>Is there a lyric video?</summary><p>Yes — an official lyric video was released on 17 December 2026. Lyrics are shown in the video; we don't reproduce them on this page.</p></details>
    <details class="faq"><summary>Is Tupac on the theme song?</summary><p>No. Tupac Shakur appears in the game as the character Amaru (voiced by Jay Pharoah), but the theme's four singers are Snoop Dogg, Tori Kelly, Satoshi Fujihara and Ado.</p></details>
    <details class="faq"><summary>Is the song on the game's soundtrack?</summary><p>It is the main theme; the physical Collector's Edition includes it on a 12-inch vinyl. A full soundtrack album has not been announced.</p></details>
  </section>

  <section class="blk">
    <h2><span class="idx">→</span> More field notes</h2>
    <div class="cards">
      <a class="card" href="/demo/"><b>Free demo — out now</b><span>Prologue in 1915 Kokura on PS5 and Xbox; save carries over.</span></a>
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>15 Jan 2027, prices, pre-order bonus, Collector's Edition vinyl.</span></a>
      <a class="card" href="/story/"><b>Story &amp; the five eras</b><span>Makoto Daito, five cities, and the announced cast.</span></a>
    </div>
  </section>
</div>
"""
song_html = page("song", "Stranger Than Heaven Theme Song — Singers & Lyric Video", "STRANGER THAN HEAVEN theme song: Snoop Dogg, Tori Kelly, Satoshi Fujihara and Ado (17 Dec 2026) — credits, in-game roles, lyric video and where to listen.", song_body)

pages = {
    "": page("", "Stranger Than Heaven Guide (2027): Release, Story, Combat", "STRANGER THAN HEAVEN releases 15 Jan 2027 on PS5, Xbox, PC and Game Pass. Story, five eras, combat, editions, demo and specs.", home_body),
    "release-date": release_html,
    "story": story_html,
    "gameplay": gameplay_html,
    "platforms": platforms_html,
    "demo": demo_html,
    "system-requirements": sysreq_html,
    "song": song_html,
    "about": about_html,
    "contact": contact_html,
    "privacy-policy": privacy_html,
    "terms": terms_html,
}

for slug, content in pages.items():
    if slug == "":
        content = content.replace('<link rel="canonical"', '<meta name="google-site-verification" content="LRTWnyP-r-KyPCvdI5odzV0N4TjOH0VV7CWzH84ohv0" />\n<link rel="canonical"', 1)
    d = ROOT if slug == "" else os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", slug or "/")

with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\n# AI search and assistant crawlers are welcome\nUser-agent: GPTBot\nUser-agent: OAI-SearchBot\nUser-agent: ChatGPT-User\nUser-agent: ClaudeBot\nUser-agent: Claude-SearchBot\nUser-agent: PerplexityBot\nUser-agent: Google-Extended\nUser-agent: Applebot-Extended\nUser-agent: CCBot\nUser-agent: meta-externalagent\nUser-agent: Bytespider\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url><loc>%s/</loc><lastmod>2026-12-19</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>' % BASE]
for s in ["release-date", "story", "gameplay", "platforms", "demo", "system-requirements", "song"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-19</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % (BASE, s))
for s in ["about", "contact", "privacy-policy", "terms"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-19</lastmod><changefreq>monthly</changefreq><priority>0.3</priority></url>' % (BASE, s))
sm.append('</urlset>')
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write("""# stranger-than-heaven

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
""")
print("done")


# ================= GEO block (added 2026-12-22) =================
# Injects FAQPage / WebSite JSON-LD into every generated page and writes llms.txt.
# Runs on every `python build.py`, so structured data and llms.txt never go stale.
import glob, html, json, re

SITE_GEO = {
    "name": "Stranger Than Heaven Field Notes",
    "tagline": "Guide to Stranger Than Heaven: release date, story, gameplay, platforms, demo, system requirements and theme song for the Ryu Ga Gotoku Studio (SEGA) action-adventure spanning five eras of Japan.",
    "facts": [
        "Developer: Ryu Ga Gotoku Studio (the Like a Dragon / Yakuza team); publisher: SEGA. Single-player action-adventure RPG.",
        "Release date: 15 January 2027. Platforms: PS5, Xbox, PC, plus Xbox Cloud and Game Pass.",
        "One protagonist across five eras of Japan (1915-1965) and five cities, from 1915 Kokura to 1965 Shinjuku.",
        "Steam (China) price: 298 yuan standard, 398 yuan Deluxe.",
        "The theme song features Snoop Dogg, Tori Kelly, Satoshi Fujiwara and Ado - details on /song/.",
        "Bonuses: pre-ordering any edition gives the in-game weapon Dosu: Kagekiri; creating a SEGA Account and linking your platform gives the Steel-Core Crowbar (announced 22 December 2026).",
    ],
    "note": "Independent fan guide, not affiliated with Ryu Ga Gotoku Studio or SEGA. Pre-release details can change; check the official store page before buying.",
}


def _geo_strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def _geo_faq_items(html_text):
    items = []
    for m in re.finditer(r'<details class="faq">\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    for m in re.finditer(r'<div class="faq"[^>]*>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</div>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return items


_geo_pages = []
for _f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
    _rel = os.path.relpath(_f, ROOT).replace("\\", "/")
    if _rel.startswith("archive/") or _rel.startswith("_") or _rel.startswith("."):
        continue
    _h = open(_f, encoding="utf-8").read()
    _slug = "" if _rel == "index.html" else _rel[:-len("/index.html")]
    _t = re.search(r"<title>(.*?)</title>", _h, re.S)
    _d = re.search(r'<meta name="description" content="(.*?)">', _h, re.S)
    _title = html.unescape(_t.group(1)).strip() if _t else _slug
    _desc = html.unescape(_d.group(1)).strip() if _d else ""
    _geo_pages.append((_slug, _title, _desc))
    if "application/ld+json" in _h:
        continue
    _blocks = []
    if _slug == "":
        _blocks.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_GEO["name"],
                        "url": BASE + "/", "description": _desc, "inLanguage": "en"})
    _faqs = _geo_faq_items(_h)
    if _faqs:
        _blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": _faqs})
    if _blocks:
        _ld = "\n".join('<script type="application/ld+json">%s</script>'
                        % json.dumps(b, ensure_ascii=False).replace("</", "<\\/") for b in _blocks)
        _h = _h.replace("</head>", _ld + "\n</head>", 1)
        open(_f, "w", encoding="utf-8", newline="\n").write(_h)

# ---- llms.txt ----
_ll = ["# " + SITE_GEO["name"], "", "> " + SITE_GEO["tagline"], "", "Key facts:", ""]
_ll += ["- " + x for x in SITE_GEO["facts"]]
_ll += ["", "## Pages", ""]
for _slug, _title, _desc in _geo_pages:
    _url = BASE + ("/" if _slug == "" else "/%s/" % _slug)
    _ll.append("- [%s](%s): %s" % (_title, _url, _desc))
_ll += ["", "## Notes", "",
        "- " + SITE_GEO["note"],
        "- Every page carries FAQPage JSON-LD mirrored from its visible FAQ; the home page also carries WebSite JSON-LD.",
        "- Rebuild: python build.py regenerates pages, sitemap.xml, JSON-LD and this llms.txt."]
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as _lf:
    _lf.write("\n".join(_ll) + "\n")
print("GEO: JSON-LD injected, llms.txt written (%d pages)" % len(_geo_pages))
