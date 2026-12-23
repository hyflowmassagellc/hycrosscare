# -*- coding: utf-8 -*-
"""Shared content for the fictional SAMPLE case review report (HyCross + Bonavia) and pricing FAQs."""

L = {
 "en": dict(
  title="Sample Case Review Report", eyebrow="Sample report", nav="Sample Report",
  h1="What your case review report looks like",
  lead="Every paid case starts with a written report like this one. The patient, hospitals and prices below are fictional and for illustration only — your report uses your own records and written estimates from the hospitals.",
  banner="SAMPLE — fictional patient, illustrative figures. Not medical advice.",
  s1="1. Case summary", case=[("Patient", "Mr. A., 61, from Almaty, Kazakhstan (fictional)"), ("Condition", "Advanced osteoarthritis of the right knee; local surgeon recommends total knee replacement"), ("Records received", "X-ray and MRI reports, 3 specialist letters, blood tests, medication list (24 pages, translated)"), ("Patient's goals", "Confirm that surgery is the right option, have it within 2 months, total budget under $25,000 if possible")],
  s2="2. Questions for the specialists", qs=["Is total knee replacement the best option now, or are there alternatives worth trying first?", "Which implant and surgical approach does the surgeon recommend, and why?", "How long should the patient stay near the hospital before flying home?", "What rehabilitation is needed, and can it be done at home in Almaty?"],
  s3="3. Options compared", th=["Option", "Earliest surgery", "Hospital estimate*", "Stay before flying home", "Notes"],
  s4="4. Estimated budget (preferred option)", bh=["Item", "Estimate"], s5="5. Timeline",
  s6="6. Suggested next steps", s6n="The decision is always the patient's, together with their doctors.",
  foot="* Illustrative ranges only. In a real report, every price comes from a written estimate issued by the hospital itself, with what it includes and excludes.",
  disc="This sample is for illustration only. HyCross / Bonavia are a care coordinator, not a medical provider; reports organise information and do not replace a physician's advice.",
  cta="Start your case review", see="See a sample case review report",
  b_our="Our fee", b_hosp="Hospital estimate", b_travel="Flights, visa, hotel and meals (2 people)", b_total="Estimated total",
 ),
 "ru": dict(
  title="Пример отчёта по случаю", eyebrow="Пример отчёта", nav="Пример отчёта",
  h1="Как выглядит отчёт по вашему случаю",
  lead="Каждый платный случай начинается с письменного отчёта, как этот. Пациент, больницы и цены ниже вымышлены и приведены только для примера — ваш отчёт составляется по вашим документам и письменным сметам больниц.",
  banner="ПРИМЕР — вымышленный пациент, ориентировочные цифры. Не является медицинской консультацией.",
  s1="1. Резюме случая", case=[("Пациент", "Г-н А., 61 год, Алматы, Казахстан (вымышленный)"), ("Состояние", "Выраженный остеоартроз правого коленного сустава; местный хирург рекомендует эндопротезирование"), ("Получены документы", "Рентген и МРТ, 3 заключения специалистов, анализы крови, список лекарств (24 стр., переведены)"), ("Цели пациента", "Убедиться, что операция — правильный выбор, провести её в течение 2 месяцев, общий бюджет по возможности до 25 000 $")],
  s2="2. Вопросы к специалистам", qs=["Является ли эндопротезирование лучшим вариантом сейчас или стоит сначала попробовать альтернативы?", "Какой имплант и хирургический доступ рекомендует хирург и почему?", "Сколько пациенту нужно оставаться рядом с больницей перед перелётом домой?", "Какая реабилитация нужна и можно ли пройти её дома в Алматы?"],
  s3="3. Сравнение вариантов", th=["Вариант", "Ближайшая операция", "Смета больницы*", "Пребывание до перелёта", "Примечания"],
  s4="4. Ориентировочный бюджет (предпочтительный вариант)", bh=["Статья", "Оценка"], s5="5. Сроки",
  s6="6. Рекомендуемые следующие шаги", s6n="Решение всегда принимает пациент вместе со своими врачами.",
  foot="* Только ориентировочные диапазоны. В реальном отчёте каждая цена берётся из письменной сметы самой больницы с указанием, что в неё входит и что нет.",
  disc="Этот пример приведён только для иллюстрации. HyCross / Bonavia — координаторы лечения, а не медицинские учреждения; отчёт систематизирует информацию и не заменяет консультацию врача.",
  cta="Начать оценку случая", see="Посмотреть пример отчёта по случаю",
  b_our="Наш гонорар", b_hosp="Смета больницы", b_travel="Перелёт, виза, отель и питание (2 человека)", b_total="Итого ориентировочно",
 ),
 "fr": dict(
  title="Exemple de rapport d'étude de dossier", eyebrow="Exemple de rapport", nav="Exemple de rapport",
  h1="À quoi ressemble votre rapport d'étude de dossier",
  lead="Chaque dossier payant commence par un rapport écrit comme celui-ci. Le patient, les hôpitaux et les prix ci-dessous sont fictifs et donnés à titre d'illustration — votre rapport s'appuie sur votre dossier et sur des devis écrits des hôpitaux.",
  banner="EXEMPLE — patient fictif, chiffres indicatifs. Ne constitue pas un avis médical.",
  s1="1. Résumé du dossier", case=[("Patient", "M. A., 61 ans, Almaty, Kazakhstan (fictif)"), ("Situation", "Arthrose avancée du genou droit ; le chirurgien local recommande une prothèse totale du genou"), ("Documents reçus", "Radiographie et IRM, 3 courriers de spécialistes, analyses sanguines, liste des médicaments (24 pages, traduites)"), ("Objectifs du patient", "Confirmer que l'opération est le bon choix, être opéré sous 2 mois, budget total si possible inférieur à 25 000 $")],
  s2="2. Questions pour les spécialistes", qs=["La prothèse totale est-elle la meilleure option aujourd'hui, ou faut-il d'abord essayer d'autres solutions ?", "Quel implant et quelle voie d'abord le chirurgien recommande-t-il, et pourquoi ?", "Combien de temps le patient doit-il rester près de l'hôpital avant de rentrer en avion ?", "Quelle rééducation est nécessaire, et peut-elle se faire à Almaty ?"],
  s3="3. Options comparées", th=["Option", "Opération au plus tôt", "Devis de l'hôpital*", "Séjour avant le retour", "Remarques"],
  s4="4. Budget estimé (option privilégiée)", bh=["Poste", "Estimation"], s5="5. Calendrier",
  s6="6. Prochaines étapes suggérées", s6n="La décision appartient toujours au patient, avec ses médecins.",
  foot="* Fourchettes indicatives uniquement. Dans un vrai rapport, chaque prix provient d'un devis écrit de l'hôpital, précisant ce qui est inclus ou non.",
  disc="Cet exemple est donné à titre d'illustration. HyCross / Bonavia sont des coordinateurs de soins, pas des établissements de santé ; le rapport organise l'information et ne remplace pas l'avis d'un médecin.",
  cta="Demander une étude de dossier", see="Voir un exemple de rapport",
  b_our="Nos honoraires", b_hosp="Devis de l'hôpital", b_travel="Vols, visa, hôtel et repas (2 personnes)", b_total="Total estimé",
 ),
 "es": dict(
  title="Ejemplo de informe de revisión de caso", eyebrow="Informe de ejemplo", nav="Informe de ejemplo",
  h1="Así es su informe de revisión de caso",
  lead="Cada caso pagado empieza con un informe escrito como este. El paciente, los hospitales y los precios son ficticios y solo ilustrativos: su informe se basa en su propia historia clínica y en presupuestos escritos de los hospitales.",
  banner="EJEMPLO — paciente ficticio, cifras ilustrativas. No es consejo médico.",
  s1="1. Resumen del caso", case=[("Paciente", "Sr. A., 61 años, de Almaty, Kazajistán (ficticio)"), ("Situación", "Artrosis avanzada de la rodilla derecha; el cirujano local recomienda prótesis total de rodilla"), ("Documentos recibidos", "Radiografía y resonancia, 3 informes de especialistas, análisis de sangre, lista de medicamentos (24 páginas, traducidas)"), ("Objetivos del paciente", "Confirmar que la cirugía es la opción correcta, operarse en 2 meses, presupuesto total menor de 25.000 US$ si es posible")],
  s2="2. Preguntas para los especialistas", qs=["¿Es la prótesis total la mejor opción ahora o conviene probar antes otras alternativas?", "¿Qué implante y abordaje recomienda el cirujano y por qué?", "¿Cuánto tiempo debe quedarse el paciente cerca del hospital antes de volar a casa?", "¿Qué rehabilitación necesita y puede hacerla en Almaty?"],
  s3="3. Opciones comparadas", th=["Opción", "Cirugía más próxima", "Presupuesto del hospital*", "Estancia antes de volver", "Notas"],
  s4="4. Presupuesto estimado (opción preferida)", bh=["Concepto", "Estimación"], s5="5. Calendario",
  s6="6. Próximos pasos sugeridos", s6n="La decisión siempre es del paciente, junto con sus médicos.",
  foot="* Rangos solo ilustrativos. En un informe real, cada precio proviene de un presupuesto escrito del propio hospital, indicando qué incluye y qué no.",
  disc="Este ejemplo es solo ilustrativo. HyCross / Bonavia son coordinadores de atención, no proveedores médicos; el informe organiza la información y no sustituye el consejo de un médico.",
  cta="Iniciar la revisión de mi caso", see="Ver un informe de ejemplo",
  b_our="Nuestros honorarios", b_hosp="Presupuesto del hospital", b_travel="Vuelos, visa, hotel y comidas (2 personas)", b_total="Total estimado",
 ),
 "zh": dict(
  title="病例评估报告样本", eyebrow="报告样本", nav="报告样本",
  h1="您的病例评估报告是什么样子",
  lead="每个付费案例都从一份这样的书面报告开始。以下患者、医院和价格均为虚构，仅作示例——您的报告会根据您本人的病历和医院出具的书面报价来写。",
  banner="样本——虚构患者，示意数字，不构成医疗建议。",
  s1="1. 病例摘要", case=[("患者", "A 先生，61 岁，来自哈萨克斯坦阿拉木图（虚构）"), ("病情", "右膝重度骨关节炎；当地医生建议做全膝关节置换"), ("已收到资料", "X 光和核磁共振报告、3 份专科意见、血液化验、用药清单（共 24 页，已翻译）"), ("患者目标", "确认手术是否是正确选择，2 个月内完成手术，总预算尽量控制在 2.5 万美元以内")],
  s2="2. 需要向专家确认的问题", qs=["现在做全膝置换是否是最佳选择，还是可以先尝试其他方案？", "医生推荐哪种假体和手术方式，为什么？", "术后需要在医院附近停留多久才能乘飞机回国？", "需要怎样的康复，能否回阿拉木图完成？"],
  s3="3. 方案对比", th=["方案", "最早手术时间", "医院报价*", "回国前停留", "说明"],
  s4="4. 预算估算（首选方案）", bh=["项目", "估算"], s5="5. 时间安排",
  s6="6. 建议的下一步", s6n="最终决定始终由患者和他的医生共同做出。",
  foot="* 仅为示意区间。正式报告中的每个价格都来自医院本身出具的书面报价，并写明包含和不包含的内容。",
  disc="本样本仅供示例。HyCross / Bonavia 是就医协调机构，不是医疗机构；报告用于整理信息，不能替代医生的意见。",
  cta="开始评估我的病例", see="查看病例评估报告样本",
  b_our="我们的服务费", b_hosp="医院报价", b_travel="机票、签证、酒店和餐饮（2 人）", b_total="估算合计",
 ),
}

# options per site: (option, earliest, estimate, stay, notes) per lang
OPT = {
 "hycross": {
  "en": [("A — U.S. academic orthopedic center", "6–8 weeks", "$45,000 – $60,000", "10–14 days", "Very high case volume; robotic-assisted surgery available"),
         ("B — U.S. specialty orthopedic hospital", "4–6 weeks", "$35,000 – $50,000", "10–14 days", "Joint-replacement focus; fixed-price package offered"),
         ("C — International department, tertiary hospital in Guangzhou, China", "1–2 weeks", "$8,000 – $13,000", "12–16 days", "English/Russian-speaking staff; within the patient's budget")],
  "ru": [("A — университетский ортопедический центр в США", "6–8 недель", "45 000 – 60 000 $", "10–14 дней", "Очень большой опыт; доступна роботизированная хирургия"),
         ("B — специализированная ортопедическая больница в США", "4–6 недель", "35 000 – 50 000 $", "10–14 дней", "Профиль — эндопротезирование; есть пакет по фиксированной цене"),
         ("C — международное отделение крупной больницы в Гуанчжоу, Китай", "1–2 недели", "8 000 – 13 000 $", "12–16 дней", "Персонал говорит по-английски и по-русски; в рамках бюджета")],
  "fr": [("A — centre orthopédique universitaire aux États-Unis", "6–8 semaines", "45 000 – 60 000 $", "10–14 jours", "Très grand volume ; chirurgie assistée par robot disponible"),
         ("B — hôpital orthopédique spécialisé aux États-Unis", "4–6 semaines", "35 000 – 50 000 $", "10–14 jours", "Spécialisé en prothèses ; forfait à prix fixe proposé"),
         ("C — département international d'un grand hôpital de Canton, Chine", "1–2 semaines", "8 000 – 13 000 $", "12–16 jours", "Personnel anglophone et russophone ; dans le budget")],
  "es": [("A — centro ortopédico universitario en EE. UU.", "6–8 semanas", "45.000 – 60.000 US$", "10–14 días", "Gran volumen de casos; cirugía asistida por robot disponible"),
         ("B — hospital ortopédico especializado en EE. UU.", "4–6 semanas", "35.000 – 50.000 US$", "10–14 días", "Especializado en prótesis; ofrece paquete a precio fijo"),
         ("C — departamento internacional de un gran hospital en Cantón, China", "1–2 semanas", "8.000 – 13.000 US$", "12–16 días", "Personal que habla inglés y ruso; dentro del presupuesto")],
 },
 "bonavia": {
  "en": [("A — International department, tertiary hospital in Guangzhou", "1–2 weeks", "$8,000 – $13,000", "12–16 days", "Large joint-surgery department; English/Russian-speaking staff"),
         ("B — Orthopedic center of a major hospital in Shenzhen", "2–3 weeks", "$9,000 – $14,000", "12–16 days", "Robotic-assisted surgery available; near Hong Kong airport"),
         ("C — Hospital in the Boao Lecheng pilot zone, Hainan", "2–4 weeks", "$10,000 – $16,000", "14–18 days", "Access to some imported implants; resort setting for recovery")],
  "ru": [("A — международное отделение крупной больницы в Гуанчжоу", "1–2 недели", "8 000 – 13 000 $", "12–16 дней", "Большое отделение хирургии суставов; персонал говорит по-английски и по-русски"),
         ("B — ортопедический центр крупной больницы в Шэньчжэне", "2–3 недели", "9 000 – 14 000 $", "12–16 дней", "Доступна роботизированная хирургия; рядом аэропорт Гонконга"),
         ("C — больница в пилотной зоне Боао Лэчэн, Хайнань", "2–4 недели", "10 000 – 16 000 $", "14–18 дней", "Доступ к некоторым импортным имплантам; курортная среда для восстановления")],
  "fr": [("A — département international d'un grand hôpital de Canton", "1–2 semaines", "8 000 – 13 000 $", "12–16 jours", "Grand service de chirurgie articulaire ; personnel anglophone et russophone"),
         ("B — centre orthopédique d'un grand hôpital de Shenzhen", "2–3 semaines", "9 000 – 14 000 $", "12–16 jours", "Chirurgie assistée par robot ; proche de l'aéroport de Hong Kong"),
         ("C — hôpital de la zone pilote de Boao Lecheng, Hainan", "2–4 semaines", "10 000 – 16 000 $", "14–18 jours", "Accès à certains implants importés ; cadre balnéaire pour la convalescence")],
  "zh": [("A — 广州某三甲医院国际医疗部", "1–2 周", "$8,000 – $13,000", "12–16 天", "关节外科规模大；有会英语、俄语的工作人员"),
         ("B — 深圳某大型医院骨科中心", "2–3 周", "$9,000 – $14,000", "12–16 天", "可做机器人辅助手术；靠近香港机场"),
         ("C — 海南博鳌乐城先行区某医院", "2–4 周", "$10,000 – $16,000", "14–18 天", "可使用部分进口假体；康复环境好")],
 },
}

# budget rows: our fee, hospital, travel, total
BUD = {"hycross": (3500, "$8,000 – $13,000", "$4,000 – $6,000", "$15,500 – $22,500"),
       "bonavia": (2500, "$8,000 – $13,000", "$4,000 – $6,000", "$14,500 – $21,500")}

TL = {
 "en": ["Week 1 — records translated, report delivered, questions sent to hospitals", "Week 2 — written estimates received; video consultation with the surgeon", "Week 3 — visa invitation letter; flights and housing booked", "Weeks 4–6 — surgery, hospital stay and first rehabilitation", "After return — 90 days of follow-up with the local doctor"],
 "ru": ["Неделя 1 — перевод документов, отчёт, вопросы отправлены в больницы", "Неделя 2 — получены письменные сметы; видеоконсультация с хирургом", "Неделя 3 — приглашение для визы; забронированы перелёт и жильё", "Недели 4–6 — операция, стационар и начало реабилитации", "После возвращения — 90 дней наблюдения вместе с местным врачом"],
 "fr": ["Semaine 1 — dossier traduit, rapport remis, questions envoyées aux hôpitaux", "Semaine 2 — devis écrits reçus ; téléconsultation avec le chirurgien", "Semaine 3 — lettre d'invitation pour le visa ; vols et logement réservés", "Semaines 4–6 — opération, hospitalisation et début de la rééducation", "Après le retour — 90 jours de suivi avec le médecin local"],
 "es": ["Semana 1 — documentos traducidos, informe entregado, preguntas enviadas a los hospitales", "Semana 2 — presupuestos escritos recibidos; videoconsulta con el cirujano", "Semana 3 — carta de invitación para la visa; vuelos y alojamiento reservados", "Semanas 4–6 — cirugía, hospitalización y primera rehabilitación", "Tras el regreso — 90 días de seguimiento con el médico local"],
 "zh": ["第 1 周——翻译病历、交付报告、向医院发出问题", "第 2 周——收到医院书面报价；与主刀医生视频面诊", "第 3 周——签证邀请函；订好机票和住宿", "第 4–6 周——手术、住院和早期康复", "回国后——与当地医生配合，随访 90 天"],
}
NEXT = {
 "hycross": {"en": ["Discuss options B and C with the patient's own doctor in Almaty", "Book video consultations with the surgeons at B and C (we arrange both)", "Choose one option; we confirm the date, deposit and visa letter in writing"],
             "ru": ["Обсудить варианты B и C с лечащим врачом в Алматы", "Видеоконсультации с хирургами B и C (организуем обе)", "Выбрать вариант; мы письменно подтверждаем дату, депозит и приглашение для визы"],
             "fr": ["Discuter des options B et C avec le médecin du patient à Almaty", "Téléconsultations avec les chirurgiens de B et C (nous organisons les deux)", "Choisir une option ; nous confirmons par écrit la date, l'acompte et la lettre de visa"],
             "es": ["Hablar de las opciones B y C con el médico del paciente en Almaty", "Videoconsultas con los cirujanos de B y C (organizamos ambas)", "Elegir una opción; confirmamos por escrito la fecha, el depósito y la carta para la visa"]},
 "bonavia": {"en": ["Discuss options A and B with the patient's own doctor in Almaty", "Book video consultations with the surgeons at A and B (we arrange both)", "Choose one option; we confirm the date, deposit and visa letter in writing"],
             "ru": ["Обсудить варианты A и B с лечащим врачом в Алматы", "Видеоконсультации с хирургами A и B (организуем обе)", "Выбрать вариант; мы письменно подтверждаем дату, депозит и приглашение для визы"],
             "fr": ["Discuter des options A et B avec le médecin du patient à Almaty", "Téléconsultations avec les chirurgiens de A et B (nous organisons les deux)", "Choisir une option ; nous confirmons par écrit la date, l'acompte et la lettre de visa"],
             "zh": ["与患者在阿拉木图的主治医生讨论方案 A 和 B", "预约 A、B 两家医院主刀医生的视频面诊（我们安排）", "选定方案后，我们书面确认手术日期、押金和签证邀请函"]},
}

def money(n, lang):
    s = f"{n:,}"
    if lang in ("en", "zh"): return "$" + s
    if lang == "es": return s.replace(",", ".") + " US$"
    return s.replace(",", "\u202f") + " $"

def conv(s, lang):
    """Convert '$8,000 – $13,000' style ranges to the lang format."""
    if lang in ("en", "zh"): return s
    import re
    return re.sub(r"\$([\d,]+)", lambda m: money(int(m.group(1).replace(",", "")), lang), s)

def report_html(site, lang, accent="#14625E", accent2="#A2472A", box="box"):
    t = L[lang]; opts = OPT[site][lang]; bud = BUD[site]
    td = 'style="padding:12px 14px;border-top:1px solid #E7E2D6;vertical-align:top;font-size:14.5px;line-height:1.55;"'
    th = 'style="text-align:left;padding:10px 14px;font-size:12px;letter-spacing:.05em;text-transform:uppercase;color:#7A817E;"'
    case = "".join(f'<tr><td {td}><strong>{k}</strong></td><td {td}>{v}</td></tr>' for k, v in t["case"])
    pref = 2 if site == "hycross" else 0
    rows = "".join(f'<tr{" style=\"background:#F3F8F6;\"" if i == pref else ""}>' + "".join(f'<td {td}>{"<strong>" + c + "</strong>" if j == 0 else c}</td>' for j, c in enumerate(o)) + "</tr>" for i, o in enumerate(opts))
    brow = [(t["b_our"], money(bud[0], lang)), (t["b_hosp"], conv(bud[1], lang)), (t["b_travel"], conv(bud[2], lang)), ("<strong>" + t["b_total"] + "</strong>", "<strong>" + conv(bud[3], lang) + "</strong>")]
    budget = "".join(f'<tr><td {td}>{a}</td><td {td} align="right">{b}</td></tr>' for a, b in brow)
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    ol = lambda xs: "".join(f'<li style="margin:6px 0;">{x}</li>' for x in xs)
    h2 = f'style="font-size:24px;margin:34px 0 12px;color:{accent};"'
    return f'''<div style="border:2px dashed {accent2};border-radius:12px;padding:12px 18px;color:{accent2};font-weight:700;font-size:15px;margin-bottom:22px;">⚠ {t["banner"]}</div>
<div class="{box}" style="padding:30px 32px;background:#FFFFFF;border:1px solid #E7E2D6;border-radius:16px;">
<h2 {h2}>{t["s1"]}</h2><div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;">{case}</table></div>
<h2 {h2}>{t["s2"]}</h2><ol style="padding-left:22px;line-height:1.6;">{ol(t["qs"])}</ol>
<h2 {h2}>{t["s3"]}</h2><div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;min-width:680px;"><thead><tr>{"".join(f"<th {th}>{h}</th>" for h in t["th"])}</tr></thead><tbody>{rows}</tbody></table></div>
<p style="font-size:13px;color:#7A817E;margin-top:8px;">{t["foot"]}</p>
<h2 {h2}>{t["s4"]}</h2><div style="overflow-x:auto;"><table style="width:100%;max-width:620px;border-collapse:collapse;">{budget}</table></div>
<h2 {h2}>{t["s5"]}</h2><ol style="padding-left:22px;line-height:1.6;">{ol(TL[lang])}</ol>
<h2 {h2}>{t["s6"]}</h2><ol style="padding-left:22px;line-height:1.6;">{ol(NEXT[site][lang])}</ol><p style="font-style:italic;color:#4A4F4C;">{t["s6n"]}</p>
</div>
<p style="font-size:13px;color:#7A817E;margin-top:16px;">{t["disc"].replace("HyCross / Bonavia are", ("HyCross Care" if site == "hycross" else "Bonavia Health") + " is").replace("HyCross / Bonavia", "HyCross Care" if site == "hycross" else "Bonavia Health")}</p>'''

FAQ = {
 "hycross": {
  "en": [("Why do you charge for the first consultation for U.S. care?", "U.S. cases need a specialist's time to review records and costs properly. The $150 is credited in full toward any paid service you buy within 60 days. The first consultation for care in China is free."),
         ("Who do I pay for the treatment itself?", "You pay the hospital directly. We never receive or hold money for treatment, and hospitals do not pay us commissions."),
         ("What if no hospital accepts my case?", "If no hospital accepts the patient after we have contacted at least three suitable hospitals, the unused part of the coordination fee is refunded, as set out in our terms."),
         ("Can the final hospital bill be higher than the estimate?", "Yes. Estimates come from the hospitals and can change if the treatment changes. We review bills with you and help ask the hospital about any charge you don't understand."),
         ("How do I pay your fee?", "By card or bank transfer, after you sign the written agreement. 50% at signing, 50% before travel or at the agreed milestone.")],
  "ru": [("Почему консультация по лечению в США платная?", "Случаи в США требуют времени специалиста на анализ документов и стоимости. 150 $ полностью засчитываются в любую платную услугу, оплаченную в течение 60 дней. Консультация по лечению в Китае бесплатна."),
         ("Кому я плачу за само лечение?", "Вы платите больнице напрямую. Мы никогда не принимаем и не храним деньги за лечение, а больницы не платят нам комиссий."),
         ("Что если ни одна больница не примет мой случай?", "Если ни одна больница не примет пациента после обращения как минимум в три подходящие больницы, неиспользованная часть гонорара за координацию возвращается согласно нашим условиям."),
         ("Может ли итоговый счёт больницы быть выше сметы?", "Да. Сметы составляют больницы, и они могут измениться при изменении лечения. Мы проверяем счета вместе с вами и помогаем задать больнице вопросы по непонятным позициям."),
         ("Как оплатить ваш гонорар?", "Картой или банковским переводом после подписания договора: 50% при подписании, 50% перед поездкой или на согласованном этапе.")],
  "fr": [("Pourquoi la première consultation pour les soins aux États-Unis est-elle payante ?", "Les dossiers américains demandent le temps d'un spécialiste pour analyser le dossier et les coûts. Les 150 $ sont entièrement déduits de tout service payant acheté dans les 60 jours. La consultation pour les soins en Chine est gratuite."),
         ("À qui dois-je payer les soins ?", "Directement à l'hôpital. Nous ne recevons ni ne détenons jamais d'argent destiné aux soins, et les hôpitaux ne nous versent aucune commission."),
         ("Et si aucun hôpital n'accepte mon dossier ?", "Si aucun hôpital n'accepte le patient après que nous en avons contacté au moins trois adaptés, la part non utilisée des honoraires de coordination est remboursée selon nos conditions."),
         ("La facture finale peut-elle dépasser le devis ?", "Oui. Les devis viennent des hôpitaux et peuvent changer si le traitement change. Nous vérifions les factures avec vous et vous aidons à interroger l'hôpital."),
         ("Comment payer vos honoraires ?", "Par carte ou virement, après la signature du contrat : 50 % à la signature, 50 % avant le départ ou à l'étape convenue.")],
  "es": [("¿Por qué se cobra la primera consulta para atención en EE. UU.?", "Los casos en EE. UU. requieren tiempo de un especialista para revisar bien la documentación y los costos. Los 150 US$ se descuentan íntegramente de cualquier servicio pagado contratado en 60 días. La consulta para atención en China es gratuita."),
         ("¿A quién pago el tratamiento?", "Directamente al hospital. Nunca recibimos ni guardamos dinero para tratamientos y los hospitales no nos pagan comisiones."),
         ("¿Y si ningún hospital acepta mi caso?", "Si ningún hospital acepta al paciente después de contactar al menos tres hospitales adecuados, se reembolsa la parte no utilizada de la coordinación, según nuestros términos."),
         ("¿Puede la factura final ser mayor que el presupuesto?", "Sí. Los presupuestos son de los hospitales y pueden cambiar si cambia el tratamiento. Revisamos las facturas con usted y le ayudamos a consultar al hospital."),
         ("¿Cómo pago sus honorarios?", "Con tarjeta o transferencia, tras firmar el acuerdo: 50 % al firmar, 50 % antes del viaje o en la etapa acordada.")],
 },
 "bonavia": {
  "en": [("Is the first consultation really free?", "Yes. The first 20-minute consultation is free and without obligation. Paid work starts only after you agree to a written quote."),
         ("Who do I pay for the treatment itself?", "You pay the hospital directly. We never receive or hold money for treatment, and we do not take hidden commissions from hospitals."),
         ("What if no hospital accepts my case?", "We tell you honestly as soon as we know. How any unused part of the fee is handled is set out in your written quote before you pay."),
         ("Can the final hospital bill be higher than the estimate?", "Yes. Estimates come from the hospitals and can change if the treatment changes. We go through the bills with you and ask the hospital about anything unclear."),
         ("How do I pay your fee?", "After you agree to the written quote, using the payment method stated in it: 50% upfront, the rest at the agreed stage.")],
  "ru": [("Первичная консультация действительно бесплатная?", "Да. Первая 20-минутная консультация бесплатна и ни к чему не обязывает. Платная работа начинается только после согласования письменного предложения."),
         ("Кому я плачу за само лечение?", "Вы платите больнице напрямую. Мы никогда не принимаем и не храним деньги за лечение и не берём скрытых комиссий от больниц."),
         ("Что если ни одна больница не примет мой случай?", "Мы честно сообщим об этом, как только узнаем. Порядок возврата неиспользованной части оплаты указывается в письменном предложении до оплаты."),
         ("Может ли итоговый счёт больницы быть выше сметы?", "Да. Сметы составляют больницы, и они могут измениться при изменении лечения. Мы разбираем счета вместе с вами и уточняем у больницы всё непонятное."),
         ("Как оплатить ваш гонорар?", "После согласования письменного предложения, способом, указанным в нём: 50% предоплата, остальное — на согласованном этапе.")],
  "fr": [("La première consultation est-elle vraiment gratuite ?", "Oui. La première consultation de 20 minutes est gratuite et sans engagement. Le travail payant commence seulement après accord sur un devis écrit."),
         ("À qui dois-je payer les soins ?", "Directement à l'hôpital. Nous ne recevons ni ne détenons jamais d'argent destiné aux soins et ne prenons aucune commission cachée."),
         ("Et si aucun hôpital n'accepte mon dossier ?", "Nous vous le disons honnêtement dès que nous le savons. Le traitement de la part non utilisée est précisé dans le devis écrit, avant tout paiement."),
         ("La facture finale peut-elle dépasser le devis ?", "Oui. Les devis viennent des hôpitaux et peuvent changer si le traitement change. Nous vérifions les factures avec vous et interrogeons l'hôpital si besoin."),
         ("Comment payer vos honoraires ?", "Après accord sur le devis écrit, selon le moyen de paiement qui y figure : 50 % d'avance, le reste à l'étape convenue.")],
  "zh": [("初步咨询真的免费吗？", "是的。首次 20 分钟咨询免费，不附带任何义务。只有在您同意书面报价后，才开始收费服务。"),
         ("治疗费付给谁？", "直接付给医院。我们从不代收或保管治疗费，也不收医院的隐藏佣金。"),
         ("如果没有医院接收怎么办？", "我们一旦知道就会如实告诉您。未使用部分的费用如何处理，会在您付款前的书面报价中写明。"),
         ("医院最终账单会比报价高吗？", "有可能。报价由医院出具，治疗方案变化时费用也会变化。我们会和您一起核对账单，有不清楚的地方帮您向医院确认。"),
         ("怎么支付你们的服务费？", "确认书面报价后，按报价中写明的方式支付：先付 50%，其余在约定阶段支付。")],
 },
}
FAQ_H = {"en": "Questions about fees", "ru": "Вопросы об оплате", "fr": "Questions sur les tarifs", "es": "Preguntas sobre precios", "zh": "费用常见问题"}
