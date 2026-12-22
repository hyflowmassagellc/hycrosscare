# -*- coding: utf-8 -*-
"""Pricing pages: care in the U.S. and care in China (EN/RU/FR/ES)."""

def money(n, lang):
    s = f"{n:,}"
    if lang == "en": return "$" + s
    if lang == "es": return s.replace(",", ".") + " US$"
    return s.replace(",", "\u202f") + " $"

W = {
 "en": dict(free="Free", from_="from {}", month="{} / month", hour="{} / hour", day="{} / day", page="{} / page", each="{} each", cost="At cost", pct="+{}%", rng="{} – {}", half="{} half day", year="{} / year"),
 "ru": dict(free="Бесплатно", from_="от {}", month="{} / мес.", hour="{} / час", day="{} / день", page="{} / стр.", each="{} за каждую", cost="По фактической стоимости", pct="+{}%", rng="{} – {}", half="{} полдня", year="{} / год"),
 "fr": dict(free="Gratuit", from_="à partir de {}", month="{} / mois", hour="{} / heure", day="{} / jour", page="{} / page", each="{} chacun", cost="Au coût réel", pct="+{} %", rng="{} – {}", half="{} demi-journée", year="{} / an"),
 "es": dict(free="Gratis", from_="desde {}", month="{} / mes", hour="{} / hora", day="{} / día", page="{} / página", each="{} cada uno", cost="Al costo", pct="+{}%", rng="{} – {}", half="{} medio día", year="{} / año"),
}

def price(p, lang):
    w = W[lang]; k = p[0]
    if k == "free": return w["free"]
    if k == "cost": return w["cost"]
    if k == "pct": return w["pct"].format(p[1])
    if k == "rng": return w["rng"].format(money(p[1], lang), money(p[2], lang))
    if k == "fix": return money(p[1], lang)
    if k == "full_half": return w["half"].format(money(p[1], lang)) + " · " + w["day"].format(money(p[2], lang))
    return w["from_" if k == "from" else k].format(money(p[1], lang))

UI = {
 "en": dict(add_h="Add-ons", n_pricing="Pricing", tab_us="Care in the U.S.", tab_cn="Care in China", svc="Service", inc="What's included", pr="Price (USD)",
            not_h="What our fee does not include", pay_h="Payment terms", b2b_h="For clinics, medical agencies and insurers",
            bench_h="How our prices compare", cta2="Book a consultation", cta2_cn="Get a free first consultation", partner_cta="Ask about a partnership",
            hero_free="Care in China: free 20-minute first consultation · Care in the U.S.: 30-minute consultation $150, credited if you go ahead", hero_nc="We are not a hospital · no hidden commissions",
            btn_free="Book a consultation", btn_us="Care in the U.S.", btn_cn="Care in China", see_prices="See prices"),
 "ru": dict(add_h="Дополнительные услуги", n_pricing="Цены", tab_us="Лечение в США", tab_cn="Лечение в Китае", svc="Услуга", inc="Что входит", pr="Цена (USD)",
            not_h="Что не входит в наш гонорар", pay_h="Условия оплаты", b2b_h="Для клиник, медицинских агентств и страховых компаний",
            bench_h="Как соотносятся наши цены", cta2="Записаться на консультацию", cta2_cn="Бесплатная первичная консультация", partner_cta="Обсудить партнёрство",
            hero_free="Лечение в Китае: бесплатная консультация 20 минут · Лечение в США: консультация 30 минут — 150 $, засчитывается при продолжении", hero_nc="Мы не больница · без скрытых комиссий",
            btn_free="Записаться на консультацию", btn_us="Лечение в США", btn_cn="Лечение в Китае", see_prices="Смотреть цены"),
 "fr": dict(add_h="Services complémentaires", n_pricing="Tarifs", tab_us="Se soigner aux États-Unis", tab_cn="Se soigner en Chine", svc="Service", inc="Ce qui est inclus", pr="Prix (USD)",
            not_h="Ce que nos honoraires n'incluent pas", pay_h="Conditions de paiement", b2b_h="Pour cliniques, agences médicales et assureurs",
            bench_h="Nos prix en perspective", cta2="Prendre rendez-vous", cta2_cn="Première consultation gratuite", partner_cta="Discuter d'un partenariat",
            hero_free="Soins en Chine : première consultation gratuite de 20 minutes · Soins aux États-Unis : consultation de 30 minutes à 150 $, déduite si vous poursuivez", hero_nc="Nous ne sommes pas un hôpital · aucune commission cachée",
            btn_free="Prendre rendez-vous", btn_us="Soins aux États-Unis", btn_cn="Soins en Chine", see_prices="Voir les tarifs"),
 "es": dict(add_h="Servicios adicionales", n_pricing="Precios", tab_us="Atención en EE. UU.", tab_cn="Atención en China", svc="Servicio", inc="Qué incluye", pr="Precio (USD)",
            not_h="Qué no incluyen nuestros honorarios", pay_h="Condiciones de pago", b2b_h="Para clínicas, agencias médicas y aseguradoras",
            bench_h="Cómo se comparan nuestros precios", cta2="Reservar una consulta", cta2_cn="Primera consulta gratuita", partner_cta="Consultar una alianza",
            hero_free="Atención en China: primera consulta gratuita de 20 minutos · Atención en EE. UU.: consulta de 30 minutos, 150 US$, descontable si continúa", hero_nc="No somos un hospital · sin comisiones ocultas",
            btn_free="Reservar una consulta", btn_us="Atención en EE. UU.", btn_cn="Atención en China", see_prices="Ver precios"),
}

# ---------- U.S. ----------
US = {
 "en": dict(title="Pricing — Medical Care in the United States | HyCross Care",
  desc="Transparent fees for international patients coming to the U.S.: records review, second opinions, hospital matching, full case coordination, patient advocates and aftercare.",
  eyebrow="Pricing · Care in the U.S.", h1="Treatment in the United States — clear fees, in writing.",
  lead="Leading U.S. centers are among the best in the world — and among the most complex to navigate. Our fees are fixed and agreed before work begins. Hospital and physician charges are always billed by the hospital, not by us.",
  groups=[
   ("Assessment", [
     ("First consultation", "30-minute video call with a U.S. care coordinator: your goals, your records, whether the U.S. is the right choice and what it may cost. Credited in full toward any paid service if you go ahead", ("fix", 150)),
     ("Records review & medical translation", "Up to 50 pages organised, translated into English and summarised for U.S. specialists", ("fix", 1500)),
     ("U.S. expert second opinion — coordination", "We prepare the case, choose the right program, submit records and explain the written opinion to you. The hospital's own fee is separate", ("fix", 2500)),
   ]),
   ("Getting treated in the U.S.", [
     ("Hospital matching & appointment", "Up to 3 centers compared, itemised estimates, deposit and appointment, invitation letter for your visa", ("fix", 4500)),
     ("Full case coordination (up to 30 days)", "Everything above plus schedule, interpreter booking, housing near the hospital, daily follow-up and bill review", ("fix", 9500)),
     ("Complex care program (up to 90 days)", "Cancer, transplant, cardiac surgery, pediatric cases: dedicated coordinator, family support, multi-specialist planning", ("from", 18000)),
     ("Executive health check-up", "Booking at a leading U.S. executive health program, travel plan, results explained in your language", ("fix", 3500)),
   ]),
   ("On-site support & aftercare", [
     ("Personal patient advocate in the U.S.", "Accompanies you to appointments, speaks with the care team, keeps the family informed", ("full_half", 900, 1500)),
     ("Medical interpreter", "Professional medical interpreter, in person or by video (minimum 2 hours)", ("hour", 95)),
     ("Aftercare — 30 days", "Follow-up questions, prescriptions and reports translated, coordination with your local doctor", ("fix", 1200)),
     ("Aftercare — 90 days", "As above, for 90 days, including follow-up video visits scheduling", ("fix", 3000)),
     ("Family health concierge (annual)", "One coordinator for the whole family: U.S. appointments, second opinions and records, all year", ("year", 12000)),
   ]),
  ],
  addons=[("Additional translation", ("page", 35)), ("Additional hospital estimate", ("each", 500)), ("Urgent start (within 72 hours)", ("pct", 30)),
          ("Medical bill review & negotiation support", ("hour", 250)), ("Airport transfers, hotel, flights", ("cost",))],
  b2b=[("Partner onboarding", "Agreement, referral process, materials in your language", ("fix", 2500)),
       ("Partner plan — Standard", "Up to 3 cases per month, reply within 48 hours", ("month", 3500)),
       ("Partner plan — Professional", "Up to 8 cases per month, reply within 24 hours, monthly report", ("month", 6500)),
       ("Additional case", "Beyond the monthly plan", ("each", 3000)),
       ("Insurers & assistance companies", "Case management for policyholders treated in the U.S.", ("from", 4000))],
  not_inc=["Hospital, physician, laboratory and pharmacy charges — paid directly to the hospital", "Hospital deposits for international self-pay patients", "Flights, visas, hotel and living costs", "The hospital's own fee for a second opinion"],
  pay=["50% when the agreement is signed, 50% before travel or at the agreed milestone", "Partner plans are prepaid monthly, minimum 3 months; 10% off for annual payment",
       "We never hold money for medical treatment — you pay the hospital directly", "Every case starts with a written agreement and a compliance check (including sanctions screening)",
       "If no hospital accepts the case, the unused part of our fee is refunded as set out in the agreement"],
  bench=["Cleveland Clinic charges international patients USD 4,500 for its virtual second opinion — the hospital's fee alone.",
         "Independent U.S. patient advocates typically charge from about $100 to $300 or more per hour."],
  sources=[("Cleveland Clinic — Virtual Second Opinions", "https://my.clevelandclinic.org/online-services/virtual-second-opinions"), ("HealthyWomen — What does it cost to hire a patient advocate?", "https://www.healthywomen.org/your-care/what-is-a-patient-advocate")]),
}
US["ru"] = dict(title="Цены — лечение в США | HyCross Care",
  desc="Прозрачные цены для иностранных пациентов, едущих в США: анализ документов, второе мнение, подбор клиники, полная координация, сопровождение и наблюдение после лечения.",
  eyebrow="Цены · Лечение в США", h1="Лечение в США — понятные цены, зафиксированные в договоре.",
  lead="Ведущие клиники США — одни из лучших в мире, но и одни из самых сложных для иностранного пациента. Наш гонорар фиксирован и согласуется до начала работы. Счета за лечение всегда выставляет сама больница, а не мы.",
  groups=[
   ("Оценка случая", [
     ("Первичная консультация", "30 минут по видео с координатором в США: ваши цели, документы, стоит ли ехать именно в США и сколько это может стоить. Полностью засчитывается в оплату услуг, если вы продолжите", ("fix", 150)),
     ("Анализ и медицинский перевод документов", "До 50 страниц: систематизация, перевод на английский и резюме для американских специалистов", ("fix", 1500)),
     ("Второе мнение экспертов США — координация", "Готовим случай, выбираем программу, передаём документы и объясняем заключение. Гонорар больницы оплачивается отдельно", ("fix", 2500)),
   ]),
   ("Лечение в США", [
     ("Подбор клиники и запись", "Сравнение до 3 центров, подробные сметы, депозит и запись, приглашение для визы", ("fix", 4500)),
     ("Полная координация (до 30 дней)", "Всё выше плюс расписание, переводчик, жильё рядом с клиникой, ежедневная связь и проверка счетов", ("fix", 9500)),
     ("Программа для сложных случаев (до 90 дней)", "Онкология, трансплантация, кардиохирургия, детские случаи: персональный координатор, поддержка семьи", ("from", 18000)),
     ("Чек-ап (executive health)", "Запись в ведущую программу check-up в США, план поездки, разбор результатов на вашем языке", ("fix", 3500)),
   ]),
   ("Сопровождение и наблюдение", [
     ("Личный пациентский представитель в США", "Сопровождает на приёмы, общается с врачами, держит семью в курсе", ("full_half", 900, 1500)),
     ("Медицинский переводчик", "Профессиональный медицинский переводчик, лично или по видео (минимум 2 часа)", ("hour", 95)),
     ("Наблюдение после лечения — 30 дней", "Вопросы врачам, перевод рецептов и заключений, связь с вашим врачом дома", ("fix", 1200)),
     ("Наблюдение после лечения — 90 дней", "То же на 90 дней, включая организацию контрольных видеоконсультаций", ("fix", 3000)),
     ("Семейный медицинский консьерж (год)", "Один координатор для всей семьи: приёмы в США, вторые мнения и документы круглый год", ("year", 12000)),
   ]),
  ],
  addons=[("Дополнительный перевод", ("page", 35)), ("Дополнительная смета клиники", ("each", 500)), ("Срочный старт (в течение 72 часов)", ("pct", 30)),
          ("Проверка медицинских счетов и помощь в переговорах", ("hour", 250)), ("Трансфер, отель, авиабилеты", ("cost",))],
  b2b=[("Подключение партнёра", "Договор, порядок направления пациентов, материалы на вашем языке", ("fix", 2500)),
       ("Партнёрский план — Стандарт", "До 3 случаев в месяц, ответ в течение 48 часов", ("month", 3500)),
       ("Партнёрский план — Профессиональный", "До 8 случаев в месяц, ответ в течение 24 часов, ежемесячный отчёт", ("month", 6500)),
       ("Дополнительный случай", "Сверх месячного плана", ("each", 3000)),
       ("Страховые и ассистанс-компании", "Ведение застрахованных, лечащихся в США", ("from", 4000))],
  not_inc=["Оплата больницы, врачей, анализов и лекарств — напрямую больнице", "Депозиты больниц для иностранных пациентов", "Авиабилеты, визы, проживание и питание", "Собственный гонорар больницы за второе мнение"],
  pay=["50% при подписании договора, 50% перед поездкой или на согласованном этапе", "Партнёрские планы — предоплата помесячно, минимум 3 месяца; скидка 10% при оплате за год",
       "Мы никогда не принимаем деньги за лечение — вы платите больнице напрямую", "Каждый случай начинается с письменного договора и проверки на соответствие требованиям (включая санкционную проверку)",
       "Если ни одна больница не примет случай, неиспользованная часть гонорара возвращается по условиям договора"],
  bench=["Cleveland Clinic берёт с иностранных пациентов 4 500 долларов только за виртуальное второе мнение — это гонорар самой больницы.",
         "Независимые пациентские представители в США обычно берут примерно от 100 до 300 долларов и более в час."],
  sources=US["en"]["sources"])
US["fr"] = dict(title="Tarifs — se soigner aux États-Unis | HyCross Care",
  desc="Tarifs transparents pour les patients internationaux aux États-Unis : analyse du dossier, deuxième avis, choix de l'hôpital, coordination complète, accompagnement et suivi.",
  eyebrow="Tarifs · Soins aux États-Unis", h1="Se soigner aux États-Unis — des tarifs clairs, par écrit.",
  lead="Les grands centres américains comptent parmi les meilleurs au monde — et parmi les plus complexes pour un patient étranger. Nos honoraires sont fixes et convenus avant tout travail. Les frais médicaux sont toujours facturés par l'hôpital, pas par nous.",
  groups=[
   ("Évaluation", [
     ("Première consultation", "30 minutes en visio avec un coordinateur aux États-Unis : vos objectifs, votre dossier, si les États-Unis sont le bon choix et le coût probable. Entièrement déduite de tout service payant si vous poursuivez", ("fix", 150)),
     ("Analyse et traduction médicale du dossier", "Jusqu'à 50 pages organisées, traduites en anglais et résumées pour les spécialistes américains", ("fix", 1500)),
     ("Deuxième avis d'experts américains — coordination", "Préparation du dossier, choix du programme, envoi et explication de l'avis écrit. Les honoraires de l'hôpital sont en sus", ("fix", 2500)),
   ]),
   ("Se faire soigner aux États-Unis", [
     ("Choix de l'hôpital et rendez-vous", "Jusqu'à 3 centres comparés, devis détaillés, acompte et rendez-vous, lettre d'invitation pour le visa", ("fix", 4500)),
     ("Coordination complète (jusqu'à 30 jours)", "Tout ce qui précède plus planning, interprète, logement près de l'hôpital, suivi quotidien et contrôle des factures", ("fix", 9500)),
     ("Programme cas complexes (jusqu'à 90 jours)", "Cancer, greffe, chirurgie cardiaque, pédiatrie : coordinateur dédié, soutien à la famille", ("from", 18000)),
     ("Bilan de santé (executive health)", "Réservation dans un grand programme américain, plan de voyage, résultats expliqués dans votre langue", ("fix", 3500)),
   ]),
   ("Accompagnement et suivi", [
     ("Accompagnateur patient personnel aux États-Unis", "Vous accompagne aux rendez-vous, échange avec l'équipe médicale, informe la famille", ("full_half", 900, 1500)),
     ("Interprète médical", "Interprète médical professionnel, sur place ou en vidéo (minimum 2 heures)", ("hour", 95)),
     ("Suivi après traitement — 30 jours", "Questions de suivi, traduction des ordonnances et comptes rendus, lien avec votre médecin", ("fix", 1200)),
     ("Suivi après traitement — 90 jours", "Idem sur 90 jours, avec organisation des téléconsultations de contrôle", ("fix", 3000)),
     ("Conciergerie santé famille (annuelle)", "Un coordinateur pour toute la famille : rendez-vous aux États-Unis, deuxièmes avis et dossiers toute l'année", ("year", 12000)),
   ]),
  ],
  addons=[("Traduction supplémentaire", ("page", 35)), ("Devis d'hôpital supplémentaire", ("each", 500)), ("Démarrage urgent (sous 72 heures)", ("pct", 30)),
          ("Contrôle et négociation des factures médicales", ("hour", 250)), ("Transferts, hôtel, vols", ("cost",))],
  b2b=[("Intégration partenaire", "Contrat, processus d'orientation, supports dans votre langue", ("fix", 2500)),
       ("Formule partenaire — Standard", "Jusqu'à 3 dossiers par mois, réponse sous 48 heures", ("month", 3500)),
       ("Formule partenaire — Professionnelle", "Jusqu'à 8 dossiers par mois, réponse sous 24 heures, rapport mensuel", ("month", 6500)),
       ("Dossier supplémentaire", "Au-delà de la formule mensuelle", ("each", 3000)),
       ("Assureurs et sociétés d'assistance", "Gestion des assurés soignés aux États-Unis", ("from", 4000))],
  not_inc=["Frais d'hôpital, de médecins, d'analyses et de pharmacie — payés directement à l'hôpital", "Acomptes demandés par les hôpitaux aux patients internationaux", "Vols, visas, hôtel et frais de séjour", "Les honoraires de l'hôpital pour un deuxième avis"],
  pay=["50 % à la signature, 50 % avant le départ ou à l'étape convenue", "Formules partenaires prépayées mensuellement, 3 mois minimum ; 10 % de remise en paiement annuel",
       "Nous ne détenons jamais d'argent destiné aux soins — vous payez l'hôpital directement", "Chaque dossier commence par un contrat écrit et un contrôle de conformité (y compris sanctions)",
       "Si aucun hôpital n'accepte le dossier, la part non utilisée de nos honoraires est remboursée selon le contrat"],
  bench=["La Cleveland Clinic facture 4 500 USD aux patients internationaux pour son deuxième avis virtuel — les seuls honoraires de l'hôpital.",
         "Les accompagnateurs patients indépendants aux États-Unis facturent en général d'environ 100 à 300 USD ou plus de l'heure."],
  sources=US["en"]["sources"])
US["es"] = dict(title="Precios — atención médica en Estados Unidos | HyCross Care",
  desc="Precios transparentes para pacientes internacionales que viajan a EE. UU.: revisión de historia clínica, segunda opinión, elección de hospital, coordinación completa, acompañamiento y seguimiento.",
  eyebrow="Precios · Atención en EE. UU.", h1="Tratamiento en Estados Unidos — precios claros y por escrito.",
  lead="Los grandes centros de EE. UU. están entre los mejores del mundo, y también entre los más complejos para un paciente extranjero. Nuestros honorarios son fijos y se acuerdan antes de empezar. Los cargos médicos siempre los factura el hospital, no nosotros.",
  groups=[
   ("Evaluación", [
     ("Primera consulta", "30 minutos por video con un coordinador en EE. UU.: sus objetivos, su historia clínica, si EE. UU. es la opción adecuada y cuánto puede costar. Se descuenta íntegramente de cualquier servicio pagado si continúa", ("fix", 150)),
     ("Revisión y traducción médica de la historia clínica", "Hasta 50 páginas ordenadas, traducidas al inglés y resumidas para especialistas de EE. UU.", ("fix", 1500)),
     ("Segunda opinión de expertos de EE. UU. — coordinación", "Preparamos el caso, elegimos el programa, enviamos la documentación y le explicamos el informe. La tarifa del hospital es aparte", ("fix", 2500)),
   ]),
   ("Tratarse en EE. UU.", [
     ("Elección de hospital y cita", "Hasta 3 centros comparados, presupuestos detallados, depósito y cita, carta de invitación para la visa", ("fix", 4500)),
     ("Coordinación completa (hasta 30 días)", "Todo lo anterior más agenda, intérprete, alojamiento cerca del hospital, seguimiento diario y revisión de facturas", ("fix", 9500)),
     ("Programa para casos complejos (hasta 90 días)", "Cáncer, trasplante, cirugía cardíaca, pediatría: coordinador dedicado y apoyo a la familia", ("from", 18000)),
     ("Chequeo ejecutivo", "Reserva en un programa líder de EE. UU., plan de viaje y resultados explicados en su idioma", ("fix", 3500)),
   ]),
   ("Acompañamiento y seguimiento", [
     ("Acompañante personal del paciente en EE. UU.", "Le acompaña a las citas, habla con el equipo médico e informa a la familia", ("full_half", 900, 1500)),
     ("Intérprete médico", "Intérprete médico profesional, presencial o por video (mínimo 2 horas)", ("hour", 95)),
     ("Seguimiento — 30 días", "Preguntas de seguimiento, traducción de recetas e informes, enlace con su médico local", ("fix", 1200)),
     ("Seguimiento — 90 días", "Igual durante 90 días, con coordinación de videoconsultas de control", ("fix", 3000)),
     ("Conserjería de salud familiar (anual)", "Un coordinador para toda la familia: citas en EE. UU., segundas opiniones y documentos todo el año", ("year", 12000)),
   ]),
  ],
  addons=[("Traducción adicional", ("page", 35)), ("Presupuesto de hospital adicional", ("each", 500)), ("Inicio urgente (en 72 horas)", ("pct", 30)),
          ("Revisión y negociación de facturas médicas", ("hour", 250)), ("Traslados, hotel, vuelos", ("cost",))],
  b2b=[("Alta de socio", "Contrato, proceso de derivación, materiales en su idioma", ("fix", 2500)),
       ("Plan de socio — Estándar", "Hasta 3 casos al mes, respuesta en 48 horas", ("month", 3500)),
       ("Plan de socio — Profesional", "Hasta 8 casos al mes, respuesta en 24 horas, informe mensual", ("month", 6500)),
       ("Caso adicional", "Fuera del plan mensual", ("each", 3000)),
       ("Aseguradoras y compañías de asistencia", "Gestión de asegurados tratados en EE. UU.", ("from", 4000))],
  not_inc=["Cargos del hospital, médicos, laboratorio y farmacia — se pagan directamente al hospital", "Depósitos que los hospitales exigen a pacientes internacionales", "Vuelos, visas, hotel y gastos de estancia", "La tarifa propia del hospital por la segunda opinión"],
  pay=["50 % al firmar el acuerdo, 50 % antes del viaje o en la etapa acordada", "Planes de socio prepagados mensualmente, mínimo 3 meses; 10 % de descuento por pago anual",
       "Nunca recibimos dinero para el tratamiento — usted paga directamente al hospital", "Cada caso empieza con un acuerdo escrito y una verificación de cumplimiento (incluidas sanciones)",
       "Si ningún hospital acepta el caso, la parte no utilizada de nuestros honorarios se reembolsa según el acuerdo"],
  bench=["Cleveland Clinic cobra a pacientes internacionales 4.500 USD por su segunda opinión virtual — solo la tarifa del hospital.",
         "Los defensores del paciente independientes en EE. UU. suelen cobrar aproximadamente de 100 a 300 USD o más por hora."],
  sources=US["en"]["sources"])

# ---------- China ----------
CN = {
 "en": dict(title="Pricing — Medical Care in China for International Patients | HyCross Care",
  desc="Fees for patients from anywhere in the world seeking treatment in China: second opinions, check-ups, hospital booking, full coordination, TCM programs and aftercare.",
  eyebrow="Pricing · Care in China", h1="Treatment in China — for patients from anywhere in the world.",
  lead="Modern hospitals in Guangzhou, Shenzhen, Hainan and other cities offer short waits and much lower costs than the U.S. or Europe. We coordinate everything in your language and agree our fee in writing before we start.",
  groups=[
   ("Assessment", [
     ("First consultation", "20-minute call or chat: your goals, your records, which city and hospital may fit", ("free",)),
     ("Records review & translation", "Up to 30 pages organised and translated into Chinese for the hospital", ("fix", 900)),
     ("Second opinion from a Chinese specialist", "Remote review by a senior specialist, written answer translated into your language", ("fix", 1800)),
   ]),
   ("Getting treated in China", [
     ("Full case coordination", "Hospital comparison and estimates, appointment, invitation letter for the visa, interpreter, daily support during treatment", ("fix", 3500)),
     ("Complex care program", "Cancer, cardiac, orthopedic and other complex cases: dedicated coordinator for the whole treatment", ("from", 6500)),
     ("Health check-up — Basic", "One-day check-up at a leading hospital, report translated", ("fix", 800)),
     ("Health check-up — Premium (2–3 days)", "Extended check-up with imaging and specialist review, results explained", ("fix", 1900)),
     ("Health check-up — VIP", "Comprehensive program, private schedule, personal companion every day", ("fix", 4500)),
     ("Traditional Chinese Medicine program (7 days)", "Consultations at a TCM hospital, treatment plan and daily coordination. Treatment costs paid to the hospital", ("fix", 2800)),
   ]),
   ("Aftercare", [
     ("Aftercare — 30 days", "Questions to the doctors, prescriptions and reports translated, contact with your local doctor", ("fix", 690)),
     ("Aftercare — 90 days", "As above, for 90 days, with follow-up video consultations arranged", ("fix", 1600)),
     ("Family annual plan", "One coordinator for the family's care in China, all year", ("year", 3900)),
   ]),
  ],
  addons=[("Additional translation", ("page", 25)), ("Medical interpreter / companion", ("full_half", 150, 250)), ("Additional hospital estimate", ("each", 350)),
          ("Urgent start (within 72 hours)", ("pct", 30)), ("Airport transfers, hotel, flights", ("cost",))],
  b2b=[("Partner onboarding", "Agreement, referral process, materials in your language", ("fix", 1500)),
       ("China Access Desk — Standard", "Up to 2 cases per month, reply within 48 hours", ("month", 2000)),
       ("China Access Desk — Professional", "Up to 5 cases per month, reply within 24 hours", ("month", 4000)),
       ("Additional case", "Beyond the monthly plan", ("each", 1500)),
       ("Insurers & assistance companies", "Case management for policyholders treated in China", ("from", 2500))],
  not_inc=["Hospital, physician, laboratory and pharmacy charges — paid directly to the hospital", "Hospital deposits", "Flights, visas, hotel and living costs", "Medication bought outside the hospital"],
  pay=US["en"]["pay"],
  bench=["Care in China often costs a fraction of the U.S. price for the same procedure — we always show you real, itemised estimates for your case.",
         "See our honest side-by-side comparison of the U.S. and China."],
  sources=[]),
}
CN["ru"] = dict(title="Цены — лечение в Китае для иностранных пациентов | HyCross Care",
  desc="Цены для пациентов со всего мира, желающих лечиться в Китае: второе мнение, чек-ап, запись в клинику, полная координация, программы китайской медицины и наблюдение.",
  eyebrow="Цены · Лечение в Китае", h1="Лечение в Китае — для пациентов из любой страны мира.",
  lead="Современные больницы Гуанчжоу, Шэньчжэня, Хайнаня и других городов — это короткие сроки ожидания и цены значительно ниже, чем в США или Европе. Мы координируем всё на вашем языке и фиксируем гонорар письменно до начала работы.",
  groups=[
   ("Оценка случая", [
     ("Первичная консультация", "20 минут: ваши цели, документы, какой город и клиника подойдут", ("free",)),
     ("Анализ и перевод документов", "До 30 страниц: систематизация и перевод на китайский для клиники", ("fix", 900)),
     ("Второе мнение китайского специалиста", "Заочный анализ ведущим специалистом, письменный ответ на вашем языке", ("fix", 1800)),
   ]),
   ("Лечение в Китае", [
     ("Полная координация", "Сравнение клиник и смет, запись, приглашение для визы, переводчик, ежедневная поддержка во время лечения", ("fix", 3500)),
     ("Программа для сложных случаев", "Онкология, кардиология, ортопедия и другие сложные случаи: персональный координатор на всё лечение", ("from", 6500)),
     ("Чек-ап — Базовый", "Обследование за один день в ведущей больнице, перевод заключения", ("fix", 800)),
     ("Чек-ап — Премиум (2–3 дня)", "Расширенное обследование с визуализацией и консультацией специалиста", ("fix", 1900)),
     ("Чек-ап — VIP", "Комплексная программа, индивидуальное расписание, личный сопровождающий каждый день", ("fix", 4500)),
     ("Программа традиционной китайской медицины (7 дней)", "Консультации в больнице ТКМ, план лечения и ежедневная координация. Лечение оплачивается больнице", ("fix", 2800)),
   ]),
   ("Наблюдение после лечения", [
     ("Наблюдение — 30 дней", "Вопросы врачам, перевод рецептов и заключений, связь с вашим врачом дома", ("fix", 690)),
     ("Наблюдение — 90 дней", "То же на 90 дней, с организацией контрольных видеоконсультаций", ("fix", 1600)),
     ("Семейный годовой план", "Один координатор для лечения всей семьи в Китае круглый год", ("year", 3900)),
   ]),
  ],
  addons=[("Дополнительный перевод", ("page", 25)), ("Медицинский переводчик / сопровождающий", ("full_half", 150, 250)), ("Дополнительная смета клиники", ("each", 350)),
          ("Срочный старт (в течение 72 часов)", ("pct", 30)), ("Трансфер, отель, авиабилеты", ("cost",))],
  b2b=[("Подключение партнёра", "Договор, порядок направления, материалы на вашем языке", ("fix", 1500)),
       ("China Access Desk — Стандарт", "До 2 случаев в месяц, ответ в течение 48 часов", ("month", 2000)),
       ("China Access Desk — Профессиональный", "До 5 случаев в месяц, ответ в течение 24 часов", ("month", 4000)),
       ("Дополнительный случай", "Сверх месячного плана", ("each", 1500)),
       ("Страховые и ассистанс-компании", "Ведение застрахованных, лечащихся в Китае", ("from", 2500))],
  not_inc=["Оплата больницы, врачей, анализов и лекарств — напрямую больнице", "Депозиты больниц", "Авиабилеты, визы, проживание и питание", "Лекарства, купленные вне больницы"],
  pay=US["ru"]["pay"],
  bench=["Лечение в Китае часто стоит в разы дешевле той же процедуры в США — мы всегда показываем реальные подробные сметы для вашего случая.",
         "Смотрите наше честное сравнение США и Китая."], sources=[])
CN["fr"] = dict(title="Tarifs — se soigner en Chine pour les patients internationaux | HyCross Care",
  desc="Tarifs pour les patients du monde entier souhaitant se soigner en Chine : deuxième avis, bilans de santé, réservation, coordination complète, programmes de médecine chinoise et suivi.",
  eyebrow="Tarifs · Soins en Chine", h1="Se soigner en Chine — pour les patients du monde entier.",
  lead="Les hôpitaux modernes de Canton, Shenzhen, Hainan et d'autres villes offrent des délais courts et des coûts bien inférieurs aux États-Unis ou à l'Europe. Nous coordonnons tout dans votre langue et fixons nos honoraires par écrit avant de commencer.",
  groups=[
   ("Évaluation", [
     ("Première consultation", "20 minutes : vos objectifs, votre dossier, la ville et l'hôpital adaptés", ("free",)),
     ("Analyse et traduction du dossier", "Jusqu'à 30 pages organisées et traduites en chinois pour l'hôpital", ("fix", 900)),
     ("Deuxième avis d'un spécialiste chinois", "Examen à distance par un spécialiste senior, réponse écrite traduite dans votre langue", ("fix", 1800)),
   ]),
   ("Se faire soigner en Chine", [
     ("Coordination complète", "Comparaison des hôpitaux et devis, rendez-vous, lettre d'invitation, interprète, soutien quotidien pendant le traitement", ("fix", 3500)),
     ("Programme cas complexes", "Cancer, cardiologie, orthopédie et autres cas complexes : coordinateur dédié pendant tout le traitement", ("from", 6500)),
     ("Bilan de santé — Essentiel", "Bilan d'une journée dans un grand hôpital, compte rendu traduit", ("fix", 800)),
     ("Bilan de santé — Premium (2–3 jours)", "Bilan approfondi avec imagerie et avis spécialisé, résultats expliqués", ("fix", 1900)),
     ("Bilan de santé — VIP", "Programme complet, planning privé, accompagnateur personnel chaque jour", ("fix", 4500)),
     ("Programme de médecine traditionnelle chinoise (7 jours)", "Consultations dans un hôpital de MTC, plan de soins et coordination quotidienne. Soins payés à l'hôpital", ("fix", 2800)),
   ]),
   ("Suivi après traitement", [
     ("Suivi — 30 jours", "Questions aux médecins, traduction des ordonnances et comptes rendus, lien avec votre médecin", ("fix", 690)),
     ("Suivi — 90 jours", "Idem sur 90 jours, avec téléconsultations de contrôle organisées", ("fix", 1600)),
     ("Formule famille annuelle", "Un coordinateur pour les soins de la famille en Chine toute l'année", ("year", 3900)),
   ]),
  ],
  addons=[("Traduction supplémentaire", ("page", 25)), ("Interprète médical / accompagnateur", ("full_half", 150, 250)), ("Devis d'hôpital supplémentaire", ("each", 350)),
          ("Démarrage urgent (sous 72 heures)", ("pct", 30)), ("Transferts, hôtel, vols", ("cost",))],
  b2b=[("Intégration partenaire", "Contrat, processus d'orientation, supports dans votre langue", ("fix", 1500)),
       ("China Access Desk — Standard", "Jusqu'à 2 dossiers par mois, réponse sous 48 heures", ("month", 2000)),
       ("China Access Desk — Professionnel", "Jusqu'à 5 dossiers par mois, réponse sous 24 heures", ("month", 4000)),
       ("Dossier supplémentaire", "Au-delà de la formule mensuelle", ("each", 1500)),
       ("Assureurs et sociétés d'assistance", "Gestion des assurés soignés en Chine", ("from", 2500))],
  not_inc=["Frais d'hôpital, de médecins, d'analyses et de pharmacie — payés directement à l'hôpital", "Acomptes des hôpitaux", "Vols, visas, hôtel et frais de séjour", "Médicaments achetés hors de l'hôpital"],
  pay=US["fr"]["pay"],
  bench=["Se soigner en Chine coûte souvent une fraction du prix américain pour le même acte — nous vous montrons toujours des devis réels et détaillés.",
         "Voir notre comparaison honnête États-Unis / Chine."], sources=[])
CN["es"] = dict(title="Precios — atención médica en China para pacientes internacionales | HyCross Care",
  desc="Precios para pacientes de todo el mundo que buscan tratamiento en China: segunda opinión, chequeos, reserva de hospital, coordinación completa, programas de medicina china y seguimiento.",
  eyebrow="Precios · Atención en China", h1="Tratamiento en China — para pacientes de cualquier parte del mundo.",
  lead="Los hospitales modernos de Cantón, Shenzhen, Hainan y otras ciudades ofrecen esperas cortas y costos mucho menores que en EE. UU. o Europa. Coordinamos todo en su idioma y fijamos nuestros honorarios por escrito antes de empezar.",
  groups=[
   ("Evaluación", [
     ("Primera consulta", "20 minutos: sus objetivos, su historia clínica, qué ciudad y hospital encajan", ("free",)),
     ("Revisión y traducción de la historia clínica", "Hasta 30 páginas ordenadas y traducidas al chino para el hospital", ("fix", 900)),
     ("Segunda opinión de un especialista chino", "Revisión a distancia por un especialista sénior, respuesta escrita traducida a su idioma", ("fix", 1800)),
   ]),
   ("Tratarse en China", [
     ("Coordinación completa", "Comparación de hospitales y presupuestos, cita, carta de invitación, intérprete y apoyo diario durante el tratamiento", ("fix", 3500)),
     ("Programa para casos complejos", "Cáncer, cardiología, ortopedia y otros casos complejos: coordinador dedicado durante todo el tratamiento", ("from", 6500)),
     ("Chequeo — Básico", "Chequeo de un día en un hospital líder, informe traducido", ("fix", 800)),
     ("Chequeo — Premium (2–3 días)", "Chequeo ampliado con imagen y revisión de especialista, resultados explicados", ("fix", 1900)),
     ("Chequeo — VIP", "Programa integral, agenda privada, acompañante personal cada día", ("fix", 4500)),
     ("Programa de medicina tradicional china (7 días)", "Consultas en un hospital de MTC, plan de tratamiento y coordinación diaria. El tratamiento se paga al hospital", ("fix", 2800)),
   ]),
   ("Seguimiento", [
     ("Seguimiento — 30 días", "Preguntas a los médicos, traducción de recetas e informes, enlace con su médico local", ("fix", 690)),
     ("Seguimiento — 90 días", "Igual durante 90 días, con videoconsultas de control organizadas", ("fix", 1600)),
     ("Plan familiar anual", "Un coordinador para la atención de la familia en China todo el año", ("year", 3900)),
   ]),
  ],
  addons=[("Traducción adicional", ("page", 25)), ("Intérprete médico / acompañante", ("full_half", 150, 250)), ("Presupuesto de hospital adicional", ("each", 350)),
          ("Inicio urgente (en 72 horas)", ("pct", 30)), ("Traslados, hotel, vuelos", ("cost",))],
  b2b=[("Alta de socio", "Contrato, proceso de derivación, materiales en su idioma", ("fix", 1500)),
       ("China Access Desk — Estándar", "Hasta 2 casos al mes, respuesta en 48 horas", ("month", 2000)),
       ("China Access Desk — Profesional", "Hasta 5 casos al mes, respuesta en 24 horas", ("month", 4000)),
       ("Caso adicional", "Fuera del plan mensual", ("each", 1500)),
       ("Aseguradoras y compañías de asistencia", "Gestión de asegurados tratados en China", ("from", 2500))],
  not_inc=["Cargos del hospital, médicos, laboratorio y farmacia — se pagan directamente al hospital", "Depósitos de los hospitales", "Vuelos, visas, hotel y gastos de estancia", "Medicamentos comprados fuera del hospital"],
  pay=US["es"]["pay"],
  bench=["Tratarse en China suele costar una fracción del precio en EE. UU. por el mismo procedimiento — siempre le mostramos presupuestos reales y detallados.",
         "Vea nuestra comparación honesta entre EE. UU. y China."], sources=[])

WHY = {'en': ('Why not contact the hospital directly?', 'Leading U.S. hospitals have excellent international offices, and if you already know exactly which hospital you want, you can contact them yourself. Families come to us when they need more than one hospital can offer:', ['Independent comparison of several U.S. centers — we are not paid to send you to any one hospital', 'Help before you choose: which specialty, which center, and whether the U.S. or China is the better fit', 'One coordinator in your language — Russian, French, Spanish, Chinese or English — from the first call to aftercare', 'Everything outside the hospital: housing, a personal companion, bill review and follow-up after you return home', 'One plan across several hospitals or specialists, instead of separate conversations with each']), 'ru': ('Почему бы не обратиться в больницу напрямую?', 'У ведущих больниц США прекрасные международные отделы, и если вы точно знаете, в какую больницу хотите, вы можете обратиться туда сами. К нам приходят семьи, которым нужно больше, чем может дать одна больница:', ['Независимое сравнение нескольких центров США — нам не платят за направление пациентов в какую-либо больницу', 'Помощь до выбора: какой специалист, какой центр и что лучше — США или Китай', 'Один координатор на вашем языке — русском, французском, испанском, китайском или английском — от первого звонка до наблюдения после лечения', 'Всё за пределами больницы: жильё, личный сопровождающий, проверка счетов и наблюдение после возвращения домой', 'Один план для нескольких больниц или специалистов вместо отдельных переговоров с каждым']), 'fr': ("Pourquoi ne pas contacter l'hôpital directement ?", "Les grands hôpitaux américains ont d'excellents services internationaux, et si vous savez déjà quel hôpital vous voulez, vous pouvez les contacter vous-même. Les familles viennent à nous lorsqu'elles ont besoin de plus que ce qu'un seul hôpital peut offrir :", ['Une comparaison indépendante de plusieurs centres américains — aucun hôpital ne nous paie pour vous orienter vers lui', "De l'aide avant de choisir : quelle spécialité, quel centre, et si les États-Unis ou la Chine conviennent mieux", 'Un seul coordinateur dans votre langue — français, russe, espagnol, chinois ou anglais — du premier appel au suivi', "Tout ce qui se passe hors de l'hôpital : logement, accompagnateur personnel, contrôle des factures et suivi après le retour", 'Un seul plan pour plusieurs hôpitaux ou spécialistes, au lieu de démarches séparées avec chacun']), 'es': ('¿Por qué no contactar directamente al hospital?', 'Los grandes hospitales de EE. UU. tienen excelentes oficinas internacionales, y si ya sabe exactamente a qué hospital quiere ir, puede contactarlas usted mismo. Las familias acuden a nosotros cuando necesitan más de lo que un solo hospital puede ofrecer:', ['Comparación independiente de varios centros de EE. UU. — ningún hospital nos paga por enviarle a él', 'Ayuda antes de elegir: qué especialidad, qué centro y si conviene más EE. UU. o China', 'Un solo coordinador en su idioma — español, ruso, francés, chino o inglés — desde la primera llamada hasta el seguimiento', 'Todo lo que ocurre fuera del hospital: alojamiento, acompañante personal, revisión de facturas y seguimiento al volver a casa', 'Un solo plan para varios hospitales o especialistas, en lugar de gestiones separadas con cada uno'])}
