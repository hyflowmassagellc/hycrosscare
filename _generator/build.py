# -*- coding: utf-8 -*-
"""HyCross Care static site generator: shared template, 4 languages."""
import sys, os, json, html
sys.path.insert(0, os.path.dirname(__file__))
from content_home import HOME
from content_pages import ABOUT, CENTERS, CHINA, VISA, PRIVACY
from content_regions import REGIONS, REGION_UI
from ui import UI, LANGS, LANGNAME
from content_more import UI_ADD
import content_pricing as _PR
for _l in UI: UI[_l].update(UI_ADD[_l]); UI[_l]["n_pricing"] = _PR.UI[_l]["n_pricing"]; UI[_l]["n_p_us"] = _PR.UI[_l]["tab_us"]; UI[_l]["n_p_cn"] = _PR.UI[_l]["tab_cn"]
import content_terms as _CT
for _l in UI: UI[_l]["n_terms"] = _CT.TERMS[_l]["n"]
import content_sample as _CS
for _l in UI: UI[_l]["n_sample"] = _CS.L[_l]["nav"]

ROOT = sys.argv[1]
BASE = "https://hycrosscare.com/"
KEY = "9848d85c-0080-49d7-96a6-a1b251d76dbb"
E = lambda s: html.escape(s, quote=True)

def fn(page, lang):
    if page == "home":
        return {"en": "index.html", "ru": "ru.html", "fr": "fr.html", "es": "es.html"}[lang]
    return f"{page}.html" if lang == "en" else f"{page}-{lang}.html"
def url(f): return BASE if f == "index.html" else BASE + f

CSS = """
  body { margin: 0; background: #FAF8F3; font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #1C2321; }
  h1, h2, h3 { font-family: 'Fraunces', Georgia, serif; font-weight: 500; margin: 0; }
  a { text-decoration: none; color: #14625E; }
  .navlink { color: #4A4F4C; font-size: 14.5px; white-space: nowrap; } .navlink:hover { color: #14625E; }
  .card { transition: transform .15s ease, box-shadow .15s ease; }
  a.card:hover, .card:hover { transform: translateY(-2px); box-shadow: 0 12px 28px rgba(28,35,33,.08); }
  input, textarea { font-family: inherit; font-size: 15px; }
  input:focus, textarea:focus, a:focus-visible, button:focus-visible { outline: 2px solid #14625E; outline-offset: 2px; }
  .wrap { max-width: 1100px; margin: 0 auto; }
  .sec { padding: 96px 56px; box-sizing: border-box; }
  .eyebrow { font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: #14625E; font-weight: 600; margin: 0 0 12px; }
  .h2 { font-size: 36px; line-height: 1.18; margin-bottom: 16px; }
  .lead { font-size: 17px; line-height: 1.7; color: #4A4F4C; max-width: 720px; margin: 0; }
  .grid { display: grid; gap: 20px; }
  .g2 { grid-template-columns: repeat(2, minmax(0,1fr)); } .g3 { grid-template-columns: repeat(3, minmax(0,1fr)); } .g4 { grid-template-columns: repeat(4, minmax(0,1fr)); }
  .box { background: #FFFFFF; border: 1px solid #E7E2D6; border-radius: 16px; padding: 28px 26px; }
  .box h3 { font-size: 20px; margin-bottom: 10px; color: #1C2321; }
  .box p { font-size: 15px; line-height: 1.65; color: #5C6460; margin: 0; }
  .btn { display: inline-block; background: #14625E; color: #FAF8F3; padding: 14px 28px; border-radius: 8px; font-size: 15.5px; font-weight: 500; border: none; cursor: pointer; }
  .btn2 { display: inline-block; border: 1px solid #C9D6D3; color: #1C2321; padding: 13px 26px; border-radius: 8px; font-size: 15.5px; background: #FFFFFF; }
  .hbtn { display: inline-block; padding: 18px 32px; border-radius: 12px; font-size: 20px; font-weight: 700; box-shadow: 0 3px 10px rgba(28,35,33,.16); }
  .list { list-style: none; padding: 0; margin: 0; }
  .list li { display: flex; gap: 12px; margin-bottom: 12px; font-size: 15.5px; line-height: 1.6; color: #2E3532; }
  .list li::before { content: "✓"; color: #14625E; font-weight: 700; flex: none; }
  .list.no li::before { content: "✕"; color: #A2472A; }
  .faq { border-top: 1px solid #E7E2D6; padding: 22px 0; }
  .faq h3 { font-size: 19px; margin-bottom: 8px; } .faq p { font-size: 15.5px; line-height: 1.7; color: #4A4F4C; margin: 0; }
  .src { font-size: 13px; color: #7A817E; line-height: 1.7; margin-top: 28px; }
  .src a { color: #7A817E; text-decoration: underline; }
  .prose p, .prose li { font-size: 16.5px; line-height: 1.8; color: #2E3532; } .prose h2 { font-size: 26px; margin: 36px 0 12px; } .prose ul { padding-left: 22px; }
  nav.top { display: flex; align-items: center; justify-content: space-between; gap: 20px; padding: 18px 56px; border-bottom: 1px solid #E7E2D6; background: rgba(250,248,243,.96); position: sticky; top: 0; z-index: 20; }
  .menu-btn { display: none; background: transparent; border: 1px solid #D5DED8; border-radius: 8px; width: 42px; height: 42px; align-items: center; justify-content: center; cursor: pointer; padding: 0; }
  .mobile-menu { flex-basis: 100%; display: flex; flex-direction: column; padding: 8px 0 6px; }
  .mobile-menu[hidden] { display: none !important; }
  .mm-lang { display: flex; gap: 12px; padding: 6px 4px 12px; font-size: 15px; border-bottom: 1px solid #ECE7DC; }
  .mm-link { display: block; padding: 13px 4px; font-size: 16px; color: #1C2321; border-bottom: 1px solid #ECE7DC; }
  .wa { position: fixed; right: 22px; bottom: 22px; width: 56px; height: 56px; border-radius: 999px; background: #14625E; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.18); z-index: 30; }
  @media (min-width: 1241px) { .mobile-menu { display: none !important; } }
  @media (max-width: 1240px) { .hide-mobile { display: none !important; } .menu-btn { display: inline-flex; } nav.top { flex-wrap: wrap; } }
  @media (max-width: 1440px) { nav.top a.btn.hide-mobile { display: none !important; } }
  @media (max-width: 980px) {
    .hide-mobile { display: none !important; } .menu-btn { display: inline-flex; } nav.top { flex-wrap: wrap; padding: 14px 18px; }
    .sec { padding: 64px 22px; } .g2, .g3 { grid-template-columns: 1fr; } .g4 { grid-template-columns: repeat(2, minmax(0,1fr)); }
    .h1 { font-size: 38px !important; } .hero-btns .hbtn { width: 100%; text-align: center; box-sizing: border-box; } .ptable thead { display: none; } .ptable tr { display: block; padding: 12px 8px; } .ptable td { display: block; padding: 4px 8px !important; width: auto !important; text-align: left !important; white-space: normal !important; } .h2 { font-size: 29px; } .stack { flex-direction: column !important; }
  }
"""
LOGO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FAF8F3" stroke-width="2.2" stroke-linecap="round"><path d="M12 4v16M4 12h16"/></svg>'

def head(lang, page, title, desc, ld=None):
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{url(fn(page, l))}">' for l in LANGS)
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else ""
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url(fn(page, lang))}">
{alts}
<link rel="alternate" hreflang="x-default" href="{url(fn(page, 'en'))}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url(fn(page, lang))}">
<meta property="og:image" content="{BASE}og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#14625E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
{ldj}<style>{CSS}</style>
</head>
<body>
'''

def nav(lang, page):
    u = UI[lang]; H = fn("home", lang)
    links = [(fn('us-centers', lang), u["n_centers"]), (fn("china-hospitals", lang), u["n_china"]), (fn("how-it-works", lang), u["n_how"]),
             (fn("pricing-us", lang), u["n_pricing"]), (fn("blog", lang), u["n_blog"]), (fn("about", lang), u["n_about"])]
    cur = fn(page, lang)
    desk = "\n".join(f'      <a class="navlink" href="{h}"' + (' style="color:#14625E;font-weight:600;"' if h == cur else '') + f'>{t}</a>' for h, t in [(H, u["n_home"])] + links)
    sw = ' <span style="color:#C9CFCB;">/</span> '.join(
        (f'<span style="color:#14625E;font-weight:600;">{LANGNAME[l]}</span>' if l == lang else f'<a class="navlink" style="font-size:12.5px;color:#7A817E;" href="{fn(page, l)}">{LANGNAME[l]}</a>') for l in LANGS)
    mlinks = "\n".join(f'      <a class="mm-link" href="{h}">{t}</a>' for h, t in [(H, u["n_home"])] + [x for x in links if "pricing" not in x[0]] + [(fn("pricing-us", lang), "💲 " + u["n_p_us"]), (fn("pricing-china", lang), "💲 " + u["n_p_cn"]), (fn("costs", lang), u["n_costs"]), (fn("sample-report", lang), "📄 " + u["n_sample"]), (fn("upload-records", lang), u["n_upload"]), (fn("visa-travel", lang), u["n_visa"]), (fn("us-vs-china", lang), u["n_compare"]), (f"{H}#regions", u["n_regions"]), (f"{H}#faq", u["n_faq"]), (fn("privacy", lang), u["n_privacy"]), (fn("terms", lang), u["n_terms"])])
    return f'''  <nav class="top">
    <a href="{H}" style="display:flex;align-items:center;gap:10px;">
      <span style="width:30px;height:30px;border-radius:8px;background:#14625E;display:inline-flex;align-items:center;justify-content:center;">{LOGO}</span>
      <span style="font-family:'Fraunces',serif;font-size:19px;font-weight:600;color:#1C2321;white-space:nowrap;">HyCross Care</span>
    </a>
    <div class="hide-mobile" style="display:flex;align-items:center;gap:22px;">
{desk}
    </div>
    <div style="display:flex;align-items:center;gap:16px;">
      <span class="hide-mobile" style="font-size:12.5px;white-space:nowrap;">{sw}</span>
      <a class="btn hide-mobile" href="{H}#contact" style="padding:10px 18px;font-size:14px;white-space:nowrap;">{u["cta"]}</a>
      <button type="button" class="menu-btn" aria-label="{u["menu"]}" aria-expanded="false" aria-controls="mobile-menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1C2321" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
    <div id="mobile-menu" class="mobile-menu" hidden>
      <div class="mm-lang">{sw}</div>
{mlinks}
      <a class="btn" href="{H}#contact" style="text-align:center;margin-top:14px;">{u["cta"]}</a>
    </div>
  </nav>
'''

def footer(lang):
    u = UI[lang]; H = fn("home", lang)
    pages = [(fn("us-centers", lang), u["n_centers"]), (fn("china-hospitals", lang), u["n_china"]), (fn("us-vs-china", lang), u["n_compare"]), (fn("how-it-works", lang), u["n_how"]), (fn("pricing-us", lang), u["n_p_us"] + " — " + u["n_pricing"]), (fn("pricing-china", lang), u["n_p_cn"] + " — " + u["n_pricing"]), (fn("costs", lang), u["n_costs"]), (fn("upload-records", lang), u["n_upload"]), (fn("sample-report", lang), u["n_sample"]), (fn("visa-travel", lang), u["n_visa"]), (fn("blog", lang), u["n_blog"]), (fn("about", lang), u["n_about"]), (fn("privacy", lang), u["n_privacy"]), (fn("terms", lang), u["n_terms"])]
    regs = [(fn(r, lang), REGIONS[r][lang]["name"]) for r in REGIONS]
    col = lambda t, items: f'<div><p style="font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#7FA39E;margin:0 0 14px;">{t}</p>' + "".join(f'<p style="margin:0 0 8px;"><a href="{h}" style="color:#C9D6D3;font-size:13.5px;">{x}</a></p>' for h, x in items) + "</div>"
    return f'''  <footer style="background:#1C2321;color:#9FB0AC;padding:56px 56px 32px;">
    <div class="wrap grid g4" style="gap:32px;">
      <div><div style="font-family:'Fraunces',serif;font-size:20px;color:#FAF8F3;margin-bottom:12px;">HyCross Care</div>
        <p style="font-size:13.5px;line-height:1.7;margin:0 0 14px;">{u["foot_about"]}</p>
        <p style="font-size:13.5px;margin:0 0 6px;"><a href="mailto:info@hycrosscare.com" style="color:#C9D6D3;">info@hycrosscare.com</a></p>
        <p style="font-size:13.5px;margin:0 0 6px;"><a href="tel:+18312244774" style="color:#C9D6D3;">+1 (831) 224-4774</a></p>
        <p style="font-size:13.5px;margin:0 0 6px;">WhatsApp: <a href="https://wa.me/18312244774" target="_blank" rel="noopener" style="color:#C9D6D3;">+1 (831) 224-4774</a></p>
        <p style="font-size:13.5px;margin:0 0 6px;">WeChat: +1 (831) 224-4774</p>
        <p style="font-size:13.5px;margin:0;">Telegram: <a href="https://t.me/+18312244774" target="_blank" rel="noopener" style="color:#C9D6D3;">+1 (831) 224-4774</a></p></div>
      {col(u["f_pages"], pages)}
      {col(u["f_regions"], regs)}
      {col(u["f_lang"], [(fn("home", l), LANGNAME[l] + " — " + UI[l]["langfull"]) for l in LANGS])}
    </div>
    <div class="wrap" style="border-top:1px solid #2E3834;margin-top:36px;padding-top:20px;font-size:12.5px;">© 2026 HyCross Care. {u["foot_disc"]}</div>
  </footer>
  <a class="wa" href="https://wa.me/18312244774" target="_blank" rel="noopener" aria-label="WhatsApp HyCross Care" style="background:#25D366;"><svg width="28" height="28" viewBox="0 0 24 24" fill="#FFFFFF"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.6-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.31l-.34-.2-3.57.93.95-3.48-.22-.36a9.39 9.39 0 0 1-1.44-5.02c0-5.2 4.23-9.43 9.44-9.43a9.4 9.4 0 0 1 9.43 9.44c0 5.2-4.24 9.43-9.44 9.43m8.03-17.46A11.26 11.26 0 0 0 12.05.72C5.8.72.7 5.8.7 12.07c0 2 .52 3.95 1.52 5.67L.6 23.28l5.67-1.49a11.3 11.3 0 0 0 5.42 1.38h.01c6.25 0 11.34-5.09 11.35-11.35 0-3.03-1.18-5.88-3.33-8.02"/></svg></a>
<script>
(function () {{
  var b = document.querySelector('.menu-btn'), m = document.getElementById('mobile-menu'); if (!b || !m) return;
  b.addEventListener('click', function () {{ var o = m.hasAttribute('hidden'); if (o) m.removeAttribute('hidden'); else m.setAttribute('hidden', ''); b.setAttribute('aria-expanded', o ? 'true' : 'false'); }});
  m.addEventListener('click', function (e) {{ if (e.target.tagName === 'A') m.setAttribute('hidden', ''); }});
}})();
</script>
</body>
</html>
'''

def page_header(eyebrow, h1, lead, cta=None, lang="en"):
    c = f'<p style="margin:28px 0 0;"><a class="btn" href="{fn("home", lang)}#contact">{cta}</a></p>' if cta else ""
    return f'''  <header class="sec" style="padding-bottom:40px;"><div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1 class="h1" style="font-size:48px;line-height:1.1;max-width:860px;margin-bottom:18px;">{h1}</h1>
    <p class="lead" style="font-size:18.5px;">{lead}</p>{c}
  </div></header>
'''
def srcline(lang, items):
    return f'<p class="src">{UI[lang]["sources"]}: ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in items) + "</p>"
def cta_band(lang):
    u = UI[lang]
    return f'''  <section class="sec" style="padding-top:0;"><div class="wrap" style="background:#14625E;color:#DCEAE7;border-radius:20px;padding:44px 40px;display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap;">
    <div><div style="font-family:'Fraunces',serif;font-size:29px;color:#FAF8F3;">{u["band_h"]}</div><div style="font-size:15.5px;margin-top:6px;">{u["band_p"]}</div></div>
    <a href="{fn('home', lang)}#contact" style="background:#FAF8F3;color:#14625E;padding:14px 28px;border-radius:8px;font-weight:600;">{u["cta"]}</a>
  </div></section>
'''
def faq_block(items):
    return "".join(f'<div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in items)
def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def write(f, s):
    open(os.path.join(ROOT, f), "w", encoding="utf-8").write(s)

import pages_impl
pages_impl.build(sys.modules[__name__])
