# -*- coding: utf-8 -*-
import copy
from content_dual import DUAL
import content_pages as CP

PATCH = {
 "en": [("the right U.S. specialists", "the right specialists in the U.S. or China"), ("ESTA or B-2 visa guidance", "ESTA, B-2 or China entry guidance"),
        ("Compare U.S. hospitals and specialists", "Compare hospitals and specialists in the U.S. and China"), ("licensed U.S. physicians do", "licensed physicians do"),
        ("the right U.S. hospital and specialist", "the right hospital and specialist in the U.S. or China")],
 "ru": [("к нужным специалистам в США", "к нужным специалистам в США или Китае"), ("Помощь с ESTA или визой B-2", "Помощь с ESTA, визой B-2 или въездом в Китай"),
        ("больницы и врачей США", "больницы и врачей США и Китая"), ("лицензированные врачи США", "лицензированные врачи"), ("больницу и врача в США", "больницу и врача в США или Китае")],
 "fr": [("bons spécialistes américains", "bons spécialistes aux États-Unis ou en Chine"), ("ESTA ou visa B-2", "ESTA, visa B-2 ou visa chinois"),
        ("hôpitaux et spécialistes américains", "hôpitaux et spécialistes aux États-Unis et en Chine"), ("des médecins américains agréés", "des médecins agréés"),
        ("spécialiste américain", "spécialiste aux États-Unis ou en Chine")],
 "es": [("especialistas adecuados en EE. UU.", "especialistas adecuados en EE. UU. o China"), ("Orientación sobre ESTA o visa B-2", "Orientación sobre ESTA, visa B-2 o entrada a China"),
        ("hospitales y especialistas de EE. UU.", "hospitales y especialistas de EE. UU. y China"), ("médicos con licencia en EE. UU.", "médicos con licencia"),
        ("especialista en EE. UU.", "especialista en EE. UU. o China")],
}
COST = {
 "en": ("How much does treatment cost?", "It varies widely by diagnosis, hospital, country and treatment plan. Care in China often costs much less than in the U.S. Most hospitals require a deposit before scheduling. We obtain an itemized estimate for your case before you decide."),
 "ru": ("Сколько стоит лечение?", "Стоимость сильно зависит от диагноза, больницы, страны и плана лечения. В Китае лечение часто стоит значительно дешевле, чем в США. Большинство больниц требуют депозит до записи. Мы получим подробную смету для вашего случая до принятия решения."),
 "fr": ("Combien coûte le traitement ?", "Cela varie selon le diagnostic, l'hôpital, le pays et le plan de traitement. Les soins en Chine coûtent souvent beaucoup moins qu'aux États-Unis. La plupart des hôpitaux demandent un acompte. Nous obtenons un devis détaillé avant votre décision."),
 "es": ("¿Cuánto cuesta el tratamiento?", "Varía mucho según el diagnóstico, el hospital, el país y el plan de tratamiento. La atención en China suele costar mucho menos que en EE. UU. La mayoría de los hospitales pide un depósito antes de programar. Obtenemos un presupuesto detallado antes de que usted decida."),
}
TR = {
 "en": dict(see="Learn more", zh="", src_cn="Hospital names follow official pilot lists and public sources."),
 "ru": dict(see="Подробнее", zh="", src_cn=""), "fr": dict(see="En savoir plus", zh="", src_cn=""), "es": dict(see="Más información", zh="", src_cn=""),
}

def P(lang, s):
    for a, b in PATCH[lang]:
        s = s.replace(a, b)
    return s
def deep(lang, v):
    if isinstance(v, str): return P(lang, v)
    if isinstance(v, (list, tuple)): return type(v)(deep(lang, x) for x in v)
    return v

def org_ld(B, lang, desc):
    return {"@context": "https://schema.org", "@type": "MedicalBusiness", "name": "HyCross Care", "url": B.BASE, "logo": B.BASE + "apple-touch-icon.png",
            "image": B.BASE + "og-image.png", "description": desc, "email": "info@hycrosscare.com", "telephone": "+1-831-224-4774",
            "areaServed": ["US", "CA", "AU", "NZ", "GB", "EU", "Africa", "Latin America", "Central Asia"], "availableLanguage": ["English", "Russian", "French", "Spanish"],
            "knowsAbout": ["Medical travel to the United States", "Medical travel to China", "Second opinions", "International patient coordination"]}

def home(B, lang):
    h = {k: deep(lang, v) for k, v in copy.deepcopy(B.HOME[lang]).items()}
    d = DUAL[lang]; h.update({k: d[k] for k in ("title", "desc", "eyebrow", "h1", "lead", "chips")})
    faq = [h["faq"][0], d["faq_choose"], d["faq_visa"], COST[lang]] + list(h["faq"][3:])
    u = B.UI[lang]
    chips = "".join(f'<span style="border:1px solid #D5DED8;border-radius:999px;padding:7px 14px;font-size:13.5px;color:#2E3532;background:#FFF;">{c}</span>' for c in h["chips"])
    def dcard(hh, tag, pts, link, href, color):
        li = "".join(f"<li>{p}</li>" for p in pts)
        return f'''<div class="box" style="border-top:4px solid {color};"><h3 style="font-size:25px;">{hh}</h3><p style="margin:0 0 18px;font-weight:500;color:{color};">{tag}</p>
        <ul class="list">{li}</ul><p style="margin:20px 0 0;"><a href="{href}" style="font-weight:600;">{link}</a></p></div>'''
    dest = f'''  <section class="sec" id="destinations" style="background:#F2EFE7;"><div class="wrap">
    <p class="eyebrow">{d["dest_eyebrow"]}</p><h2 class="h2">{d["dest_h"]}</h2><p class="lead">{d["dest_lead"]}</p>
    <div class="grid g2" style="margin-top:36px;">
      {dcard(d["us_h"], d["us_tag"], d["us_pts"], d["us_link"], B.fn("us-centers", lang), "#14625E")}
      {dcard(d["cn_h"], d["cn_tag"], d["cn_pts"], d["cn_link"], B.fn("china-hospitals", lang), "#A2472A")}
    </div>
    <p style="margin-top:24px;"><a href="{B.fn("us-vs-china", lang)}" style="font-weight:600;">{B.UI[lang]["n_compare"]} →</a></p>
    {B.srcline(lang, [CP.S_USCIPP, CP.S_SH, CP.S_SZ])}
  </div></section>
'''
    svc = "".join(f'<div class="box"><h3>{t}</h3><p>{x}</p></div>' for t, x in h["svc"])
    steps = "".join(f'<div class="box"><div style="font-family:Fraunces,serif;font-size:30px;color:#14625E;margin-bottom:8px;">{i+1:02d}</div><h3 style="font-size:18px;">{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(h["steps"]))
    regs = "".join(f'<a class="box card" href="{B.fn(r, lang)}" style="display:block;"><h3 style="font-size:19px;">{B.REGIONS[r][lang]["name"]}</h3><p>{B.REGION_UI[lang]["us_h"]} · {B.REGION_UI[lang]["cn_h"]} →</p></a>' for r in B.REGIONS)
    do = "".join(f"<li>{x}</li>" for x in h["do"]); dont = "".join(f"<li>{x}</li>" for x in h["dont"])
    consent = h["f_consent"].replace("{privacy}", B.fn("privacy", lang))
    inp = 'style="width:100%;box-sizing:border-box;padding:13px 14px;border:1px solid #D5DED8;border-radius:8px;background:#FFF;"'
    lab = 'style="display:block;font-size:13.5px;font-weight:500;margin:0 0 6px;color:#2E3532;"'
    form = f'''  <section class="sec" id="contact" style="background:#F2EFE7;"><div class="wrap grid g2" style="gap:48px;align-items:start;">
    <div><p class="eyebrow">{h["form_eyebrow"]}</p><h2 class="h2">{h["form_h"]}</h2><p class="lead">{h["form_lead"]}</p>
      <p style="margin-top:26px;font-size:15.5px;line-height:1.9;"><a href="mailto:info@hycrosscare.com">info@hycrosscare.com</a><br><a href="tel:+18312244774">+1 (831) 224-4774</a><br>
        WhatsApp: <a href="https://wa.me/18312244774" target="_blank" rel="noopener">+1 (831) 224-4774</a><br>
        WeChat: +1 (831) 224-4774<br>
        Telegram: <a href="https://t.me/+18312244774" target="_blank" rel="noopener">+1 (831) 224-4774</a></p>
      <p style="margin-top:22px;"><a class="btn2" href="{B.fn("upload-records", lang)}">🔒 {B.UI[lang]["n_upload"]}</a></p></div>
    <form id="inquiry" class="box" style="display:grid;gap:16px;">
      <input type="hidden" name="access_key" value="{B.KEY}">
      <input type="hidden" name="subject" value="New case review request – HyCross Care ({lang.upper()})">
      <input type="hidden" name="from_name" value="HyCross Care website">
      <input type="hidden" name="page_language" value="{lang}">
      <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
      <div><label {lab} for="f-name">{h["f_name"]}</label><input id="f-name" name="name" required {inp}></div>
      <div class="grid g2" style="gap:16px;"><div><label {lab} for="f-email">{h["f_email"]}</label><input id="f-email" type="email" name="email" required {inp}></div>
        <div><label {lab} for="f-phone">{h["f_phone"]}</label><input id="f-phone" name="phone" {inp}></div></div>
      <div class="grid g2" style="gap:16px;"><div><label {lab} for="f-lang">{h["f_lang"]}</label><input id="f-lang" name="preferred_language" placeholder="{h["f_lang_ph"]}" {inp}></div>
        <div><label {lab} for="f-country">{h["f_country"]}</label><input id="f-country" name="country" {inp}></div></div>
      <div><label {lab} for="f-dest">{d["us_h"]} / {d["cn_h"]}</label><select id="f-dest" name="destination" {inp}><option>{d["chips"][0]}</option><option>{d["us_h"]}</option><option>{d["cn_h"]}</option></select></div>
      <div><label {lab} for="f-msg">{h["f_msg"]}</label><textarea id="f-msg" name="message" rows="5" required {inp}></textarea></div>
      <p style="font-size:13px;color:#5C6460;margin:0;line-height:1.6;">{h["f_note"]}<br>{consent}</p>
      <button class="btn" type="submit">{h["f_submit"]}</button>
      <p id="inquiry-status" role="status" style="margin:0;font-size:14.5px;"></p>
    </form>
  </div></section>
<script>
document.getElementById('inquiry').addEventListener('submit', function (e) {{
  e.preventDefault(); var f = e.target, s = document.getElementById('inquiry-status'), b = f.querySelector('button');
  s.style.color = '#4A4F4C'; s.textContent = {h["m_sending"]!r}; b.disabled = true;
  fetch('https://api.web3forms.com/submit', {{ method: 'POST', headers: {{ 'Accept': 'application/json' }}, body: new FormData(f) }})
    .then(function (r) {{ return r.json(); }})
    .then(function (j) {{ if (j.success) {{ s.style.color = '#14625E'; s.textContent = {h["m_ok"]!r}; f.reset(); }} else throw 0; }})
    .catch(function () {{ s.style.color = '#A2472A'; s.textContent = {h["m_err"]!r}; }})
    .finally(function () {{ b.disabled = false; }});
}});
</script>
'''
    ld = [org_ld(B, lang, h["desc"]), B.faq_ld(faq)]
    out = B.head(lang, "home", h["title"], h["desc"], ld) + B.nav(lang, "home") + f'''  <header class="sec" style="padding-top:88px;padding-bottom:80px;"><div class="wrap">
    <p class="eyebrow">{h["eyebrow"]}</p>
    <h1 class="h1" style="font-size:56px;line-height:1.07;max-width:900px;margin-bottom:22px;">{h["h1"]}</h1>
    <p class="lead" style="font-size:19px;max-width:780px;">{h["lead"]}</p>
    <div style="display:flex;flex-wrap:wrap;gap:8px;margin:28px 0 34px;">{chips}</div>
    <div class="hero-btns" style="display:flex;flex-wrap:wrap;gap:14px;"><a class="hbtn" href="#contact" style="background:#14625E;color:#FFF;">{PR.UI[lang]["btn_free"]}</a><a class="hbtn" href="{B.fn("pricing-us", lang)}" style="background:#1F3A5F;color:#FFF;">🇺🇸 {PR.UI[lang]["btn_us"]}</a><a class="hbtn" href="{B.fn("pricing-china", lang)}" style="background:#A2472A;color:#FFF;">🇨🇳 {PR.UI[lang]["btn_cn"]}</a></div>
    <p style="margin:16px 0 0;font-size:14.5px;color:#4A4F4C;">✓ {PR.UI[lang]["hero_free"]} &nbsp;·&nbsp; {PR.UI[lang]["hero_nc"]}</p>
  </div></header>
''' + dest + f'''  <section class="sec" id="services"><div class="wrap"><p class="eyebrow">{h["svc_eyebrow"]}</p><h2 class="h2">{h["svc_h"]}</h2>
    <div class="grid g3" style="margin-top:32px;">{svc}</div></div></section>
  <section class="sec" id="process" style="padding-top:0;"><div class="wrap"><p class="eyebrow">{h["proc_eyebrow"]}</p><h2 class="h2">{h["proc_h"]}</h2>
    <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(190px,1fr));margin-top:32px;">{steps}</div></div></section>
  <section class="sec" id="regions" style="background:#F2EFE7;"><div class="wrap"><p class="eyebrow">{h["reg_eyebrow"]}</p><h2 class="h2">{h["reg_h"]}</h2><p class="lead">{h["reg_lead"]}</p>
    <div class="grid g3" style="margin-top:32px;">{regs}</div>
    <p style="margin-top:26px;"><a href="{B.fn("visa-travel", lang)}" style="font-weight:600;">{h["more_visa"]}</a></p></div></section>
  <section class="sec" id="scope"><div class="wrap"><p class="eyebrow">{h["scope_eyebrow"]}</p><h2 class="h2">{h["scope_h"]}</h2>
    <div class="grid g2" style="margin-top:28px;"><div class="box"><h3>{h["do_h"]}</h3><ul class="list">{do}</ul></div><div class="box"><h3>{h["dont_h"]}</h3><ul class="list no">{dont}</ul></div></div></div></section>
  <section class="sec" id="faq" style="padding-top:0;"><div class="wrap" style="max-width:860px;"><p class="eyebrow">{h["faq_eyebrow"]}</p><h2 class="h2">{h["faq_h"]}</h2>
    <div style="margin-top:20px;">{B.faq_block(faq)}</div>{B.srcline(lang, [CP.S_VWP, CP.S_B2, CP.S_CN30, CP.S_NIA])}</div></section>
''' + form + B.footer(lang)
    B.write(B.fn("home", lang), out)

def centers(B, lang):
    c = CP.CENTERS[lang]
    groups = ""
    for g, gt in c["g"].items():
        cards = "".join(f'<div class="box" style="padding:22px;"><h3 style="font-size:18px;margin-bottom:6px;">{n}</h3><p style="font-size:14px;">{city}</p></div>' for n, city, gg in CP.US if gg == g)
        groups += f'<h2 class="h2" style="font-size:27px;margin:44px 0 18px;">{gt}</h2><div class="grid g3">{cards}</div>'
    why = "".join(f"<li>{x}</li>" for x in c["why"])
    out = B.head(lang, "us-centers", c["title"], c["desc"], org_ld(B, lang, c["desc"])) + B.nav(lang, "us-centers") + B.page_header(c["eyebrow"], c["h1"], c["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">{groups}
    <div class="box" style="margin-top:48px;"><h3>{c["why_h"]}</h3><ul class="list" style="margin-top:14px;">{why}</ul></div>
    <p class="src">{c["disc"]}</p>{B.srcline(lang, [CP.S_USCIPP, CP.S_MAYO, CP.S_CC, CP.S_STAN, CP.S_UCLA])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("us-centers", lang), out)

def china(B, lang):
    c = CP.CHINA[lang]
    why = "".join(f'<div class="box"><h3>{t}</h3><p>{x}</p></div>' for t, x in c["why"])
    groups = ""
    for g, gt in c["g"].items():
        cards = "".join(f'<div class="box" style="padding:22px;"><h3 style="font-size:18px;margin-bottom:6px;">{n}</h3><p style="font-size:14px;">{zh}</p></div>' for n, zh, gg in CP.CN if gg == g)
        groups += f'<h2 class="h2" style="font-size:27px;margin:44px 0 18px;">{gt}</h2><div class="grid g3">{cards}</div>'
    out = B.head(lang, "china-hospitals", c["title"], c["desc"], org_ld(B, lang, c["desc"])) + B.nav(lang, "china-hospitals") + B.page_header(c["eyebrow"], c["h1"], c["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <div class="grid g4">{why}</div>{groups}
    <p class="src">{c["disc"]}</p>{B.srcline(lang, [CP.S_GD, CP.S_SZ, CP.S_SH, CP.S_LC])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("china-hospitals", lang), out)

def visa(B, lang):
    v = CP.VISA[lang]
    blk = lambda items: "".join(f'<div class="box"><h3 style="font-size:19px;">{t}</h3><p>{x}</p></div>' for t, x in items)
    tips = "".join(f"<li>{x}</li>" for x in v["tips"])
    out = B.head(lang, "visa-travel", v["title"], v["desc"]) + B.nav(lang, "visa-travel") + B.page_header(v["eyebrow"], v["h1"], v["lead"], None, lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <h2 class="h2" style="font-size:30px;">{v["us_h"]}</h2><div class="grid g2" style="margin-top:20px;">{blk(v["us"])}</div>
    <h2 class="h2" style="font-size:30px;margin-top:56px;">{v["cn_h"]}</h2><div class="grid g2" style="margin-top:20px;">{blk(v["cn"])}</div>
    <div class="box" style="margin-top:48px;"><h3>{v["tips_h"]}</h3><ul class="list" style="margin-top:14px;">{tips}</ul></div>
    {B.srcline(lang, [CP.S_VWP, CP.S_B2, CP.S_CN30, CP.S_NIA, CP.S_KG, CP.S_RU])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("visa-travel", lang), out)

def about(B, lang):
    a = CP.ABOUT[lang]
    vals = "".join(f'<div class="box"><h3>{t}</h3><p>{x}</p></div>' for t, x in a["values"])
    prom = "".join(f"<li>{x}</li>" for x in a["promise"])
    out = B.head(lang, "about", a["title"], a["desc"], org_ld(B, lang, a["desc"])) + B.nav(lang, "about") + B.page_header(a["eyebrow"], a["h1"], a["intro"], None, lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <div class="grid g2"><div class="box" style="background:#14625E;border:none;"><p class="eyebrow" style="color:#BFD8D3;">{a["mission_h"]}</p><h3 style="font-size:26px;color:#FAF8F3;line-height:1.3;">{a["mission"]}</h3></div>
      <div class="box"><p class="eyebrow">{a["vision_h"]}</p><h3 style="font-size:26px;line-height:1.3;">{a["vision"]}</h3></div></div>
    <h2 class="h2" style="margin-top:64px;">{a["values_h"]}</h2><div class="grid g3" style="margin-top:20px;">{vals}</div>
    <div class="box" style="margin-top:48px;"><h3>{a["promise_h"]}</h3><ul class="list" style="margin-top:14px;">{prom}</ul></div>
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("about", lang), out)

def privacy(B, lang):
    p = CP.PRIVACY[lang]
    body = "".join(f"<h2>{t}</h2><p>{x}</p>" for t, x in p["sections"])
    out = B.head(lang, "privacy", p["title"], p["title"]) + B.nav(lang, "privacy") + f'''  <section class="sec"><div class="wrap prose" style="max-width:800px;"><h1 class="h1" style="font-size:44px;">{p["h1"]}</h1><p style="color:#7A817E;font-size:14px;">{p["updated"]}</p>{body}</div></section>
''' + B.footer(lang)
    B.write(B.fn("privacy", lang), out)

def sample(B, lang):
    t = CS.L[lang]
    out = B.head(lang, "sample-report", t["title"] + " — HyCross Care", t["lead"], org_ld(B, lang, t["lead"])) + B.nav(lang, "sample-report") + B.page_header(t["eyebrow"], t["h1"], t["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap" style="max-width:1000px;">
    {CS.report_html("hycross", lang)}
    <p style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap;"><a class="hbtn" href="{B.fn("home", lang)}#contact" style="background:#14625E;color:#FFF;">{t["cta"]}</a><a class="hbtn" href="{B.fn("pricing-us", lang)}" style="background:#1F3A5F;color:#FFF;">🇺🇸 {PR.UI[lang]["tab_us"]}</a><a class="hbtn" href="{B.fn("pricing-china", lang)}" style="background:#A2472A;color:#FFF;">🇨🇳 {PR.UI[lang]["tab_cn"]}</a></p>
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("sample-report", lang), out)

def terms(B, lang):
    p = CT.TERMS[lang]
    body = "".join(f"<h2>{t}</h2><p>{x}</p>" for t, x in p["sections"])
    out = B.head(lang, "terms", p["title"], p["title"]) + B.nav(lang, "terms") + f'''  <section class="sec"><div class="wrap prose" style="max-width:800px;"><h1 class="h1" style="font-size:44px;">{p["h1"]}</h1><p style="color:#7A817E;font-size:14px;">{p["updated"]}</p>{body}</div></section>
''' + B.footer(lang)
    B.write(B.fn("terms", lang), out)

def region(B, lang, slug):
    r = B.REGIONS[slug][lang]; ui = B.REGION_UI[lang]
    why = "".join(f"<li>{x}</li>" for x in r["why"])
    others = " · ".join(f'<a href="{B.fn(s, lang)}">{B.REGIONS[s][lang]["name"]}</a>' for s in B.REGIONS if s != slug)
    title = f'{r["h1"]} — HyCross Care'
    out = B.head(lang, slug, title, r["lead"], org_ld(B, lang, r["lead"])) + B.nav(lang, slug) + B.page_header(ui["eyebrow"] + " · " + r["name"], r["h1"], r["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <div class="grid g2">
      <div class="box" style="border-top:4px solid #14625E;"><h3>{ui["us_h"]}</h3><p>{r["us"]}</p><p style="margin-top:16px;"><a href="{B.fn("us-centers", lang)}" style="font-weight:600;">{B.UI[lang]["n_centers"]} →</a></p></div>
      <div class="box" style="border-top:4px solid #A2472A;"><h3>{ui["cn_h"]}</h3><p>{r["cn"]}</p><p style="margin-top:16px;"><a href="{B.fn("china-hospitals", lang)}" style="font-weight:600;">{B.UI[lang]["n_china"]} →</a></p></div>
    </div>
    <div class="box" style="margin-top:24px;"><h3>{ui["why_h"]}</h3><ul class="list" style="margin-top:14px;">{why}</ul></div>
    <p class="src">{ui["check"]} <a href="{B.fn("visa-travel", lang)}">{B.UI[lang]["n_visa"]} →</a></p>
    <p style="margin-top:28px;font-size:15px;line-height:2;"><strong>{ui["all_h"]}:</strong> {others}</p>
    {B.srcline(lang, [CP.S_VWP, CP.S_CN30, CP.S_NIA])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn(slug, lang), out)


import content_more as CM
def how(B, lang):
    c = CM.HOW[lang]
    tl = "".join(f'<div class="box"><div style="font-family:Fraunces,serif;font-size:28px;color:#14625E;margin-bottom:8px;">{i+1:02d}</div><h3 style="font-size:18px;">{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(c["timeline"]))
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    out = B.head(lang, "how-it-works", c["title"], c["desc"], org_ld(B, lang, c["desc"])) + B.nav(lang, "how-it-works") + B.page_header(c["eyebrow"], c["h1"], c["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <h2 class="h2" style="font-size:30px;">{c["t_h"]}</h2><div class="grid g4" style="margin-top:20px;">{tl}</div>
    <div class="grid g2" style="margin-top:48px;">
      <div class="box" style="border-top:4px solid #14625E;"><h3>{c["r_h"]}</h3><ul class="list" style="margin-top:14px;">{li(c["report"])}</ul><p style="margin-top:16px;"><a href="{B.fn("sample-report", lang)}" style="font-weight:700;">📄 {CS.L[lang]["see"]} →</a></p></div>
      <div class="box" style="border-top:4px solid #A2472A;"><h3>{c["s_h"]}</h3><ul class="list" style="margin-top:14px;">{li(c["secure"])}</ul><p style="margin-top:16px;"><a class="btn" href="{B.fn("upload-records", lang)}">🔒 {B.UI[lang]["n_upload"]}</a></p></div>
    </div>
    <div class="box" style="margin-top:24px;"><h3>{c["d_h"]}</h3><ul class="list" style="margin-top:14px;">{li(c["during"])}</ul></div>
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("how-it-works", lang), out)

def costs(B, lang):
    c = CM.COSTS[lang]
    pts = "".join(f'<div class="box"><h3>{t}</h3><p>{x}</p></div>' for t, x in c["pts"])
    out = B.head(lang, "costs", c["title"], c["desc"], [org_ld(B, lang, c["desc"]), B.faq_ld(c["faq"])]) + B.nav(lang, "costs") + B.page_header(c["eyebrow"], c["h1"], c["lead"], B.UI[lang]["cta"], lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <div class="grid g2">{pts}</div>
    <p style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap;"><a class="hbtn" href="{B.fn("pricing-us", lang)}" style="background:#1F3A5F;color:#FFF;">🇺🇸 {PR.UI[lang]["tab_us"]} — {PR.UI[lang]["see_prices"]}</a><a class="hbtn" href="{B.fn("pricing-china", lang)}" style="background:#A2472A;color:#FFF;">🇨🇳 {PR.UI[lang]["tab_cn"]} — {PR.UI[lang]["see_prices"]}</a></p>
    <div style="max-width:860px;margin-top:56px;">{B.faq_block(c["faq"])}</div>
    {B.srcline(lang, [CP.S_SH, CP.S_MAYO, CP.S_CC])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("costs", lang), out)

def compare(B, lang):
    c = CM.COMPARE[lang]
    th = "".join(f'<th style="text-align:left;padding:14px 16px;font-family:Fraunces,serif;font-weight:500;font-size:18px;{"color:#14625E;" if i==1 else "color:#A2472A;" if i==2 else ""}">{h}</th>' for i, h in enumerate(c["cols"]))
    tr = "".join(f'<tr style="border-top:1px solid #E7E2D6;"><td style="padding:14px 16px;font-weight:600;font-size:14.5px;vertical-align:top;width:20%;">{a}</td><td style="padding:14px 16px;font-size:15px;line-height:1.6;color:#2E3532;vertical-align:top;">{b}</td><td style="padding:14px 16px;font-size:15px;line-height:1.6;color:#2E3532;vertical-align:top;">{d}</td></tr>' for a, b, d in c["rows"])
    out = B.head(lang, "us-vs-china", c["title"], c["desc"], org_ld(B, lang, c["desc"])) + B.nav(lang, "us-vs-china") + B.page_header(c["eyebrow"], c["h1"], c["lead"], None, lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <div class="box" style="padding:8px;overflow-x:auto;"><table style="width:100%;border-collapse:collapse;min-width:640px;"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
    <p class="src">{c["note"]}</p>
    <div class="grid g2" style="margin-top:28px;"><div class="box"><h3>{c["choose_h"]}</h3><p>{c["choose"]}</p><p style="margin-top:18px;"><a class="btn" href="{B.fn("home", lang)}#contact">{B.UI[lang]["cta"]}</a></p></div>
      <div class="box"><h3>{B.UI[lang]["n_centers"]} · {B.UI[lang]["n_china"]}</h3><p style="line-height:2;"><a href="{B.fn("us-centers", lang)}">{B.UI[lang]["n_centers"]} →</a><br><a href="{B.fn("china-hospitals", lang)}">{B.UI[lang]["n_china"]} →</a><br><a href="{B.fn("visa-travel", lang)}">{B.UI[lang]["n_visa"]} →</a></p></div></div>
    {B.srcline(lang, [CP.S_USCIPP, CP.S_SZ, CP.S_LC, CP.S_VWP, CP.S_CN30])}
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("us-vs-china", lang), out)

import content_blog as CB
import content_pricing as PR
import content_terms as CT
import content_sample as CS
def blog_fn(slug, lang): return f"blog-{slug}.html" if lang == "en" else f"blog-{slug}-{lang}.html"
def blog(B, lang):
    u = CB.BLOG_UI[lang]
    def cards(cat):
        return "".join(f'''<a class="box card" href="{blog_fn(p["slug"], lang)}" style="display:block;border-top:4px solid {"#14625E" if cat=="us" else "#A2472A"};"><p class="eyebrow" style="font-size:11.5px;color:{"#14625E" if cat=="us" else "#A2472A"};">{u["cat_" + cat]}</p><h3 style="font-size:20px;line-height:1.35;">{p[lang]["title"]}</h3><p>{p[lang]["desc"]}</p><p style="margin-top:14px;font-weight:600;color:#14625E;">{u["read"]}</p></a>''' for p in CB.POSTS if p["cat"] == cat)
    out = B.head(lang, "blog", u["title"], u["desc"], org_ld(B, lang, u["desc"])) + B.nav(lang, "blog") + B.page_header(u["eyebrow"], u["h1"], u["lead"], None, lang) + f'''  <section class="sec" style="padding-top:0;"><div class="wrap">
    <h2 class="h2" style="font-size:28px;">{u["cat_us"]}</h2><div class="grid g3" style="margin-top:20px;">{cards("us")}</div>
    <h2 class="h2" style="font-size:28px;margin-top:56px;">{u["cat_cn"]}</h2><div class="grid g3" style="margin-top:20px;">{cards("cn")}</div>
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn("blog", lang), out)

def post(B, lang, p):
    u = CB.BLOG_UI[lang]; a = p[lang]; f = blog_fn(p["slug"], lang)
    body = "".join(f"<h2>{x[3:]}</h2>" if x.startswith("## ") else f"<p>{x}</p>" for x in a["body"])
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": p["date"], "inLanguage": lang,
          "author": {"@type": "Organization", "name": "HyCross Care"}, "publisher": {"@type": "Organization", "name": "HyCross Care", "logo": {"@type": "ImageObject", "url": B.BASE + "apple-touch-icon.png"}},
          "mainEntityOfPage": B.BASE + f, "image": B.BASE + "og-image.png"}
    h = B.head(lang, "home", a["title"] + " | HyCross Care", a["desc"], ld)
    # fix canonical/hreflang/og:url for post
    import re
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{B.BASE}{f}">', h)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{B.BASE}{f}">', h)
    h = re.sub(r'<link rel="alternate" hreflang="(\w+(?:-\w+)?)" href="[^"]*">', lambda m: f'<link rel="alternate" hreflang="{m.group(1)}" href="{B.BASE}{blog_fn(p["slug"], "en" if m.group(1)=="x-default" else m.group(1))}">', h)
    h = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    n = B.nav(lang, "home")
    n = re.sub(r'(style="font-size:12\.5px;color:#7A817E;" )href="(index|ru|fr|es)\.html">', lambda m: f'{m.group(1)}href="{blog_fn(p["slug"], {"index":"en"}.get(m.group(2), m.group(2)))}">', n)
    cat = u["cat_" + p["cat"]]; col = "#14625E" if p["cat"] == "us" else "#A2472A"
    out = h + n + f'''  <article class="sec"><div class="wrap prose" style="max-width:760px;">
    <p style="margin:0 0 18px;"><a href="{B.fn("blog", lang)}">{u["back"]}</a></p>
    <p class="eyebrow" style="color:{col};">{cat} · {p["date"]}</p>
    <h1 class="h1" style="font-size:42px;line-height:1.15;margin-bottom:18px;">{a["title"]}</h1>
    <p class="lead" style="font-size:18.5px;">{a["desc"]}</p>
    {body}
    <p class="src" style="border-top:1px solid #E7E2D6;padding-top:18px;margin-top:36px;">{u["disc"]}</p>
    {B.srcline(lang, p["sources"])}
  </div></article>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(f, out)

def upload(B, lang):
    c = CM.UPLOAD[lang]
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    steps = "".join(f'<div class="box"><div style="font-family:Fraunces,serif;font-size:28px;color:#14625E;margin-bottom:8px;">{i+1:02d}</div><p>{x}</p></div>' for i, x in enumerate(c["how"]))
    out = B.head(lang, "upload-records", c["title"], c["desc"], org_ld(B, lang, c["desc"])) + B.nav(lang, "upload-records") + f'''  <header class="sec" style="padding-top:80px;padding-bottom:40px;"><div class="wrap">
    <p class="eyebrow">{c["eyebrow"]}</p><h1 class="h1" style="font-size:46px;line-height:1.1;max-width:820px;margin-bottom:18px;">{c["h1"]}</h1>
    <p class="lead" style="max-width:760px;">{c["lead"]}</p>
    <p style="margin-top:28px;"><a class="btn" href="{CM.UPLOAD_URL}" target="_blank" rel="noopener" style="font-size:17px;padding:16px 30px;">🔒 {c["btn"]}</a></p>
    <p style="font-size:14px;color:#5C6460;margin-top:14px;">{c["fill_first"]} <a href="{B.fn("home", lang)}#contact">→</a></p>
  </div></header>
  <section class="sec" style="padding-top:0;"><div class="wrap">
    <h2 class="h2" style="font-size:28px;">{c["how_h"]}</h2><div class="grid g4" style="margin-top:20px;">{steps}</div>
    <div class="grid g3" style="margin-top:40px;">
      <div class="box"><h3>{c["what_h"]}</h3><ul class="list" style="margin-top:12px;">{li(c["what"])}</ul></div>
      <div class="box"><h3>{c["tips_h"]}</h3><ul class="list" style="margin-top:12px;">{li(c["tips"])}</ul></div>
      <div class="box" style="border-top:4px solid #14625E;"><h3>{c["priv_h"]}</h3><ul class="list" style="margin-top:12px;">{li(c["priv"])}</ul><p style="margin-top:12px;"><a href="{B.fn("privacy", lang)}">{B.UI[lang]["n_privacy"]} →</a></p></div>
    </div>
  </div></section>
''' + B.footer(lang)
    B.write(B.fn("upload-records", lang), out)

def pricing(B, lang, which):
    c = (PR.US if which == "us" else PR.CN)[lang]; u = PR.UI[lang]; pg = "pricing-" + ("us" if which == "us" else "china")
    col = "#1F3A5F" if which == "us" else "#A2472A"
    tab = lambda w, t: f'<a href="{B.fn("pricing-" + w, lang)}" style="padding:12px 22px;border-radius:999px;font-weight:700;font-size:16px;{"background:" + ("#1F3A5F" if w=="us" else "#A2472A") + ";color:#FFF;" if (w=="us")==(which=="us") else "background:#FFF;color:#1C2321;border:1px solid #D5DED8;"}">{t}</a>'
    tabs = f'<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:26px;">{tab("us", "🇺🇸 " + u["tab_us"])}{tab("china", "🇨🇳 " + u["tab_cn"])}</div>'
    def table(rows, three=True):
        tr = "".join(f'<tr style="border-top:1px solid #E7E2D6;"><td style="padding:14px 16px;font-weight:600;font-size:15px;vertical-align:top;width:28%;">{a}</td>' + (f'<td style="padding:14px 16px;font-size:14.5px;line-height:1.6;color:#4A4F4C;vertical-align:top;">{b}</td>' if three else '') + f'<td style="padding:14px 16px;font-weight:700;font-size:16px;color:{col};white-space:nowrap;vertical-align:top;text-align:right;">{PR.price(pr, lang)}</td></tr>' for (a, b, pr) in rows)
        th = f'<tr><th style="text-align:left;padding:12px 16px;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:#7A817E;">{u["svc"]}</th>' + (f'<th style="text-align:left;padding:12px 16px;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:#7A817E;">{u["inc"]}</th>' if three else '') + f'<th style="text-align:right;padding:12px 16px;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:#7A817E;">{u["pr"]}</th></tr>'
        return f'<div class="box" style="padding:6px;overflow-x:auto;"><table class="ptable" style="width:100%;border-collapse:collapse;"><thead>{th}</thead><tbody>{tr}</tbody></table></div>'
    groups = "".join(f'<h2 class="h2" style="font-size:27px;margin:44px 0 16px;">{g}</h2>{table(rows)}' for g, rows in c["groups"])
    addons = table([(a, "", pr) for a, pr in c["addons"]], three=False)
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    srcs = "".join(f'<br><a href="{h}" target="_blank" rel="noopener">{t}</a>' for t, h in c["sources"])
    bench = f'<div class="box" style="margin-top:44px;border-left:5px solid {col};"><h3>{u["bench_h"]}</h3><ul class="list" style="margin-top:12px;">{li(c["bench"])}</ul>' + (f'<p style="margin-top:12px;"><a href="{B.fn("us-vs-china", lang)}" style="font-weight:600;">{B.UI[lang]["n_compare"]} →</a></p>' if which != "us" else '') + (f'<p class="src" style="margin-top:12px;">{srcs[4:]}</p>' if srcs else '') + '</div>'
    why = ""
    if which == "us":
        wh, wl, wp = PR.WHY[lang]
        why = f'<div class="box" style="margin-top:28px;border-top:4px solid #14625E;"><h3 style="font-size:24px;">{wh}</h3><p style="margin:10px 0 14px;">{wl}</p><ul class="list">{li(wp)}</ul></div>'
    out = B.head(lang, pg, c["title"], c["desc"], [org_ld(B, lang, c["desc"]), B.faq_ld(CS.FAQ["hycross"][lang])]) + B.nav(lang, pg) + f'''  <header class="sec" style="padding-bottom:20px;"><div class="wrap">
    <p class="eyebrow" style="color:{col};">{c["eyebrow"]}</p>
    <h1 class="h1" style="font-size:48px;line-height:1.1;max-width:880px;margin-bottom:18px;">{c["h1"]}</h1>
    <p class="lead" style="font-size:18.5px;">{c["lead"]}</p>{tabs}
  </div></header>
  <section class="sec" style="padding-top:0;"><div class="wrap">
    {groups}
    <h2 class="h2" style="font-size:27px;margin:44px 0 16px;">{u["add_h"]}</h2>{addons}
    {bench}
    {why}
    <div class="grid g2" style="margin-top:28px;">
      <div class="box"><h3>{u["not_h"]}</h3><ul class="list no" style="margin-top:12px;">{li(c["not_inc"])}</ul></div>
      <div class="box"><h3>{u["pay_h"]}</h3><ul class="list" style="margin-top:12px;">{li(c["pay"])}</ul><p style="margin-top:12px;"><a href="{B.fn("terms", lang)}" style="font-weight:600;">{CT.TERMS[lang]["h1"]} →</a></p></div>
    </div>
    <p style="margin-top:22px;"><a href="{B.fn("sample-report", lang)}" style="font-weight:700;font-size:17px;">📄 {CS.L[lang]["see"]} →</a></p>
    <h2 class="h2" id="partners" style="font-size:27px;margin:52px 0 16px;">{u["b2b_h"]}</h2>{table(c["b2b"])}
    <h2 class="h2" style="font-size:27px;margin:52px 0 16px;">{CS.FAQ_H[lang]}</h2><div style="max-width:860px;">{B.faq_block(CS.FAQ["hycross"][lang])}</div>
    <p style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap;"><a class="hbtn" href="{B.fn("home", lang)}#contact" style="background:#14625E;color:#FFF;">{u["cta2"] if which == "us" else u["cta2_cn"]}</a><a class="hbtn" href="{B.fn("home", lang)}#contact" style="background:#FFF;color:#1C2321;border:2px solid #1C2321;">{u["partner_cta"]}</a></p>
  </div></section>
''' + B.cta_band(lang) + B.footer(lang)
    B.write(B.fn(pg, lang), out)

def build(B):
    pages = ["home", "pricing-us", "pricing-china", "us-centers", "china-hospitals", "us-vs-china", "how-it-works", "costs", "upload-records", "blog", "visa-travel", "about", "privacy", "terms", "sample-report"] + list(B.REGIONS)
    for lang in B.LANGS:
        pricing(B, lang, "us"); pricing(B, lang, "cn"); terms(B, lang); sample(B, lang); home(B, lang); centers(B, lang); china(B, lang); visa(B, lang); about(B, lang); privacy(B, lang); how(B, lang); costs(B, lang); compare(B, lang); blog(B, lang); upload(B, lang)
        for p in CB.POSTS: post(B, lang, p)
        for s in B.REGIONS: region(B, lang, s)
    # sitemap
    import os
    xs = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in pages:
        for l in B.LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l2}" href="{B.url(B.fn(p, l2))}"/>' for l2 in B.LANGS)
            xs.append(f'<url><loc>{B.url(B.fn(p, l))}</loc><lastmod>2026-12-21</lastmod>{alts}</url>')
    for p in CB.POSTS:
        for l in B.LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l2}" href="{B.BASE}{blog_fn(p["slug"], l2)}"/>' for l2 in B.LANGS)
            xs.append(f'<url><loc>{B.BASE}{blog_fn(p["slug"], l)}</loc><lastmod>{p["date"]}</lastmod>{alts}</url>')
    xs.append("</urlset>")
    B.write("sitemap.xml", "\n".join(xs) + "\n")
    B.write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: https://hycrosscare.com/sitemap.xml\n")
    lines = ["# HyCross Care", "", "> U.S.-based care coordination for international patients who want specialty care in the United States or China: second opinions, hospital matching, cost estimates, visa and travel support, interpreters. Languages: English, Russian, French, Spanish. Contact: info@hycrosscare.com, +1 (831) 224-4774. HyCross Care does not diagnose or treat; licensed physicians do.", "", "## Main pages"]
    for p, t in [("home", "Home"), ("us-centers", "U.S. hospitals with international patient programs"), ("china-hospitals", "Hospitals in China for international patients"), ("us-vs-china", "U.S. or China: comparison"), ("how-it-works", "How it works and what the case review report includes"), ("pricing-us", "Pricing: medical care in the U.S."), ("pricing-china", "Pricing: medical care in China"), ("costs", "Costs, deposits and payment"), ("upload-records", "Upload medical records securely"), ("visa-travel", "Visa and travel rules for medical care in the U.S. and China"), ("about", "About, mission, vision and values"), ("terms", "Terms of service and refund policy"), ("sample-report", "Sample case review report (fictional example)")]:
        lines.append(f"- [{t}]({B.url(B.fn(p, 'en'))})")
    lines += ["", "## Patients by region"] + [f"- [{B.REGIONS[s]['en']['name']}]({B.url(B.fn(s, 'en'))})" for s in B.REGIONS]
    lines += ["", "## Blog"] + [f"- [{p['en']['title']}]({B.BASE}{blog_fn(p['slug'], 'en')})" for p in CB.POSTS]
    lines += ["", "## Other languages", "- Russian: https://hycrosscare.com/ru.html", "- French: https://hycrosscare.com/fr.html", "- Spanish: https://hycrosscare.com/es.html", ""]
    B.write("llms.txt", "\n".join(lines))
    print("pages:", len(pages) * len(B.LANGS))
