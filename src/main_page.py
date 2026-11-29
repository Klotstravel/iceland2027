"""Страница /main — копия главной klotstravel.com (Тильда), из поездок только Исландия.
Собирается из src/template.html: берутся шапка, стили, скрипты, отзывы, контакты, меню;
середина страницы (обложка → поездки) — своя, из этого файла."""

HEAD_TITLE = 'Klots Travel — путешествия в самые красивые места на планете'
HEAD_DESC = 'Авторские поездки малыми группами до 8 человек с Петром Клоцем: Исландия 2027.'

CSS = """
/* обложка — расстановка как на Тильде (замерено 29.11.2026) */
.cover.main{display:block;padding:0;background-position:0% 50%}
.cover.main>.cv{position:absolute;top:50%;left:min(calc(50% + 295px), calc(100% - 450px));width:860px;transform:translate(-50%,-141px);text-align:center}
.cover.main h1{font-size:90px;line-height:104px;margin:0}
.cover.main .lead{font-size:36px;font-weight:700;letter-spacing:2.5px;line-height:56px;text-transform:uppercase;max-width:760px;margin:5px auto 65px}
.cover.main .btn{display:inline-flex;align-items:center;justify-content:center;width:175px;height:50px;padding:0;border-radius:25px;font-size:15px;margin:0 30px}
.cover.main .b-trips{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.6);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.cover.main .b-trips:hover{background:#fff;color:var(--ink)}
.hello{display:grid;grid-template-columns:1fr 1.15fr;gap:48px;align-items:center;max-width:1080px;margin:0 auto}
.hello img{width:100%;border-radius:18px;display:block}
.hello h2{text-align:left;margin:0 0 4px}
.hello .who{font-size:20px;color:var(--muted);margin:0 0 20px}
.hello p{margin:0 0 14px}
.tours{display:grid;grid-template-columns:1fr 1fr;gap:40px;max-width:1080px;margin:40px auto 0}
.tour{display:flex;flex-direction:column;text-decoration:none;color:inherit}
.tour .ph{overflow:hidden;border-radius:16px;aspect-ratio:7/5;background:#eee}
.tour .ph img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}
.tour:hover .ph img{transform:scale(1.04)}
.tour h3{font-size:28px;line-height:1.2;margin:24px 0 10px;color:var(--ink)}
.tour .td{color:var(--red);font-weight:700;font-size:16px;line-height:1.5;margin:0 0 14px}
.tour p{margin:0 0 22px}
.tour .go{align-self:flex-start;margin-top:auto;background:var(--red);color:#fff;font-weight:700;font-size:16px;padding:13px 40px;border-radius:12px;transition:background .2s}
.tour:hover .go{background:#9a1414}
@media (max-width:760px){
  .cover.main>.cv{left:0;right:0;top:0;bottom:0;width:auto;transform:none}
  .cover.main>.cv>*{position:absolute;left:50%;transform:translateX(-50%);margin:0}
  .cover.main .lead{top:calc(50% - 239px);width:300px;font-size:18px;line-height:28px}
  .cover.main h1{top:calc(50% - 105px);width:340px;font-size:34px;line-height:40px}
  .cover.main .btn{margin:0}
  .cover.main .b-trips{top:calc(50% + 83px)}
  .cover.main .b-about{top:calc(50% + 178px)}
  .hello{grid-template-columns:1fr;gap:26px}
  .tours{grid-template-columns:1fr;gap:44px}
  .tour h3{font-size:24px;margin-top:18px}
}
"""

HEADER_NAV = """    <nav>
      <a href="#about">Обо мне</a>
      <a href="#trips">Поездки</a>
      <a href="#reviews">Отзывы</a>
      <a href="#contact">Контакты</a>
    </nav>"""

MIDDLE = """<section class="cover main" id="top" style="background-image:url(img/main/cover.jpg)">
  <div class="cv">
    <h1>Peter Klots Travel</h1>
    <p class="lead">Путешествия в самые красивые места на планете</p>
    <a class="btn b-about" href="#about">Обо мне</a>
    <a class="btn b-trips" href="#trips">Поездки</a>
  </div>
  <a class="scroll" href="#about" aria-label="Листать вниз"></a>
</section>

<section class="sec" id="about">
  <div class="wrap hello reveal">
    <div data-gallery><img src="img/main/about.jpg" alt="Петр Клоц у водопада" loading="lazy"></div>
    <div>
      <h2>Всем привет!</h2>
      <p class="who">Меня зовут Петр Клоц</p>
      <p>Я путешествую по самым интересным и красивым местам на нашей планете и организовываю туры в мои любимые страны.</p>
      <p>Посетил 70 стран от Аргентины до Японии и от ЮАР до Норвегии, фотографировал львов в Ботсване, закат над Рио-де-Жанейро, цветение сакуры в Сеуле и рассветы в Доломитах. И за более чем 20 поездок исколесил всю Исландию.</p>
      <p>С 2018 года я создаю туры, где участники осуществляют свои мечты: увидеть вулканы и водопады, северное сияние и ледники. В отличной компании и с ураганом эмоций.</p>
      <p>По образованию я математик и финансист, в душе перфекционист и, планируя поездку, моя цель составить оптимальный маршрут, забронировать самое удачное жилье и учесть все нюансы.</p>
      <p>Приглашаю вас в следующие поездки, туда, где я уже был сам, а теперь мечтаю показать эти потрясающие места и вам!</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <h2 class="reveal">Что вас ждет:</h2>
    <div class="perks">
      <div class="perk reveal"><h3>Поездки продуманы до мелочей!</h3><p>Составлены оптимальные маршруты и продуманы все нюансы поездки. С вас - просто быть и кайфовать!</p></div>
      <div class="perk reveal"><h3>Лучшие локации и оптимальные маршруты</h3><p>Моя мечта и задача - показать вам самое лучшее и самое интересное, передать вам свою любовь к тем местам, куда мы едем. Судя по отзывам, это удается:)</p></div>
      <div class="perk reveal"><h3>Консультации по всем вопросам</h3><p>У вас будет вся информация о том, что с собой взять, а что не стоит, какую одежду, обувь, что и где будем есть, <b>объясню все детали</b> и отвечу на любые вопросы, чтобы сделать поездку <b>максимально комфортной!</b></p></div>
      <div class="perk reveal"><h3>Компактная группа</h3><p>Одна из важных составляющих поездки - группа и атмосфера в ней. Размер группы до 8 человек, отличное количество для того, чтобы быть единой веселой командой!</p></div>
      <div class="perk reveal"><h3>Комфортное размещение и автомобили</h3><p>Во всех поездках мы живем в комфортабельных коттеджах и гостиницах в комнатах с размещением по 2 человека. Некоторые дома имеют террасу, горячую ванну на улице, барбекю и находятся в потрясающих местах.</p><p>В Исландии мы передвигаемся на полноприводных комфортабельных кроссоверах, проедем туда, куда не доедут туристы на легковушках и автобусах. В машине 4 человека - каждый у окна!</p></div>
      <div class="perk reveal"><h3>Лучшие фото и видео</h3><p>Вы сделаете фотографии с <b>лучших ракурсов</b>, я покажу их, а также у меня всегда с собой профессиональный <b>фотоаппарат и дрон</b>, чтобы сделать самые бомбические фото и видео.</p></div>
    </div>
  </div>
</section>

<section class="sec" id="trips">
  <div class="wrap">
    <h2 class="reveal">Предстоящие поездки:</h2>
    <div class="tours">
      <a class="tour reveal" href="../summer/">
        <div class="ph"><img src="img/cover01.jpg" alt="Исландия летом: ледниковая лагуна" loading="lazy"></div>
        <h3>Исландия лето 2027</h3>
        <div class="td">Июнь: 3-10, 10-17, 17-24, 24.06-1.07<br>Июль: 1-8, 8-15</div>
        <p>Водопады, вулканы, гейзеры и космические пейзажи!<br>Запад, юг и центр страны, бесконечный день, цветение люпинов, тупики.</p>
        <span class="go">Подробнее</span>
      </a>
      <a class="tour reveal" href="../sep/">
        <div class="ph"><img src="img/sep/cover01.jpg" alt="Исландия в сентябре: геотермальная зона Керлингарфьёдль" loading="lazy"></div>
        <h3>Исландия сентябрь 2027</h3>
        <div class="td">2-9 сентября<br>9-16 сентября<br>16-23 сентября</div>
        <p>Водопады, вулканы, гейзеры и космические пейзажи!<br>Запад, юг и центр страны, регион "Марс", золотая осень и северное сияние.</p>
        <span class="go">Подробнее</span>
      </a>
    </div>
  </div>
</section>

"""

BOTTOMNAV = """<nav class="bottomnav" id="bottomnav">
  <a href="#about"><img src="img/main/nav-me.svg" alt=""><span>Обо мне</span></a>
  <a href="#trips"><img src="img/main/nav-trips.svg" alt=""><span>Поездки</span></a>
  <a href="#reviews"><img src="img/nav-reviews.svg" alt=""><span>Отзывы</span></a>
  <a href="#contact"><img src="img/main/nav-contact.svg" alt=""><span>Контакты</span></a>
</nav>"""


def cut(t, start, end_marker):
    """Вырезать от start до end_marker (не включая) — вернуть (до, после)."""
    i = t.index(start)
    j = t.index(end_marker, i)
    return t[:i], t[j:]


def make(t):
    """t — шаблон тура, уже с подставленными {{…}} (отзывы и т.д.), до правки путей."""
    import re
    t = re.sub(r'<title>.*?</title>', '<title>' + HEAD_TITLE + '</title>', t, count=1)
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + HEAD_DESC + '">', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Peter Klots Travel">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Путешествия в самые красивые места на планете">', t, count=1)
    t = t.replace('</style>', CSS + '</style>', 1)
    # меню в шапке
    a, b = cut(t, '    <nav>\n      <a href="#top">', '    </nav>')
    t = a + HEADER_NAV + b[len('    </nav>'):]
    # середина: от обложки до отзывов
    a, b = cut(t, '<section class="cover"', '<section class="sec" id="reviews">')
    t = a + MIDDLE + b
    # программа не нужна
    a, b = cut(t, '<section class="sec program" id="program">', '<section class="sec contact" id="contact">')
    t = a + b
    # контакты — как на главной Тильды
    t = re.sub(r'<h2>Записаться и задать любые вопросы\. Пишите мне:</h2>', '<h2>Пишите мне, чтобы записаться в поездки и задать любые вопросы</h2>', t, count=1)
    t = t.replace('src="img/bio01.jpg"', 'src="img/main/me.jpg"', 1)
    t = t.replace('<p class="role">Организатор поездки</p>', '<p class="role">Организатор поездок</p>', 1)
    t = re.sub(r'\n\s*<p class="bio">.*?</p>', '', t, count=1, flags=re.S)
    # финальная лента фото не нужна
    a, b = cut(t, '<section class="sec tight">', '<footer>')
    t = a + b
    # нижнее меню
    a, b = cut(t, '<nav class="bottomnav" id="bottomnav">', '</nav>')
    t = a + BOTTOMNAV + b[len('</nav>'):]
    return t
