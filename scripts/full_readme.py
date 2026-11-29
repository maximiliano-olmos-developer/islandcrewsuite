# Generador de README completos en 7 idiomas (EN · ES · DE · PT · ZH · PL · RU) con el estilo de Island Crew / ENODEUS.
# Cada repositorio define su contenido en un dict SPEC; todo el texto de cada README sale en su idioma.
# Uso: python3 scripts/full_readme.py   (lee scripts/readme_spec.py)
import os, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_kit as K

LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"
LANGS = [("en", "English"), ("es", "Español"), ("de", "Deutsch"), ("pt", "Português"), ("zh", "中文"), ("pl", "Polski"), ("ru", "Русский")]
FLAG = {"en": "🇬🇧", "es": "🇪🇸", "de": "🇩🇪", "pt": "🇵🇹", "zh": "🇨🇳", "pl": "🇵🇱", "ru": "🇷🇺"}

C = {
 "en": dict(nav=["WHAT IT IS", "FEATURES", "HOW IT WORKS", "GALLERY", "TECH STACK", "LICENSE"],
   sec=[("WHAT IT IS", "the problem it solves"), ("FEATURES", "what it does, module by module"), ("HOW IT WORKS", "from input to verified result"), ("GALLERY", "real screens and images"),
        ("TECH STACK", "what it is built with"), ("GET STARTED", "run it on your machine"), ("LINKS", "web, verification and related projects"), ("LICENSE", "ownership and use")],
   h=["✨ What it is", "⚡ Features", "🔁 How it works", "📸 Gallery", "🛠️ Tech stack", "🚀 Get started", "🔗 Links", "📜 License"],
   lic="Proprietary software by {me} for {org}. **All rights reserved.** For licensing or collaboration, write to **{mail}**.",
   priv="The source code of this repository is private.", by="Created by", made="Made in the Canary Islands 🌴", flow="Flow"),
 "es": dict(nav=["QUÉ ES", "FUNCIONES", "CÓMO FUNCIONA", "GALERÍA", "TECNOLOGÍA", "LICENCIA"],
   sec=[("QUÉ ES", "el problema que resuelve"), ("FUNCIONES", "qué hace, módulo a módulo"), ("CÓMO FUNCIONA", "de la entrada al resultado verificado"), ("GALERÍA", "pantallas e imágenes reales"),
        ("TECNOLOGÍA", "con qué está construido"), ("EMPEZAR", "ejecútalo en tu equipo"), ("ENLACES", "web, verificación y proyectos relacionados"), ("LICENCIA", "titularidad y uso")],
   h=["✨ Qué es", "⚡ Funciones", "🔁 Cómo funciona", "📸 Galería", "🛠️ Tecnología", "🚀 Empezar", "🔗 Enlaces", "📜 Licencia"],
   lic="Software propietario de {me} para {org}. **Todos los derechos reservados.** Para licencias o colaboraciones, escribe a **{mail}**.",
   priv="El código fuente de este repositorio es privado.", by="Creado por", made="Hecho en Canarias 🌴", flow="Flujo"),
 "de": dict(nav=["WAS ES IST", "FUNKTIONEN", "SO FUNKTIONIERT ES", "GALERIE", "TECHNOLOGIE", "LIZENZ"],
   sec=[("WAS ES IST", "das Problem, das es löst"), ("FUNKTIONEN", "was es kann, Modul für Modul"), ("SO FUNKTIONIERT ES", "von der Eingabe zum geprüften Ergebnis"), ("GALERIE", "echte Screens und Bilder"),
        ("TECHNOLOGIE", "womit es gebaut ist"), ("LOSLEGEN", "auf deinem Rechner starten"), ("LINKS", "Web, Verifizierung und verwandte Projekte"), ("LIZENZ", "Eigentum und Nutzung")],
   h=["✨ Was es ist", "⚡ Funktionen", "🔁 So funktioniert es", "📸 Galerie", "🛠️ Technologie", "🚀 Loslegen", "🔗 Links", "📜 Lizenz"],
   lic="Proprietäre Software von {me} für {org}. **Alle Rechte vorbehalten.** Für Lizenzen oder Zusammenarbeit schreib an **{mail}**.",
   priv="Der Quellcode dieses Repositorys ist privat.", by="Erstellt von", made="Made in den Kanaren 🌴", flow="Ablauf"),
 "pt": dict(nav=["O QUE É", "FUNÇÕES", "COMO FUNCIONA", "GALERIA", "TECNOLOGIA", "LICENÇA"],
   sec=[("O QUE É", "o problema que resolve"), ("FUNÇÕES", "o que faz, módulo a módulo"), ("COMO FUNCIONA", "da entrada ao resultado verificado"), ("GALERIA", "ecrãs e imagens reais"),
        ("TECNOLOGIA", "com que está construído"), ("COMEÇAR", "executa-o no teu computador"), ("LINKS", "web, verificação e projetos relacionados"), ("LICENÇA", "titularidade e uso")],
   h=["✨ O que é", "⚡ Funções", "🔁 Como funciona", "📸 Galeria", "🛠️ Tecnologia", "🚀 Começar", "🔗 Links", "📜 Licença"],
   lic="Software proprietário de {me} para {org}. **Todos os direitos reservados.** Para licenças ou colaborações, escreve para **{mail}**.",
   priv="O código-fonte deste repositório é privado.", by="Criado por", made="Feito nas Ilhas Canárias 🌴", flow="Fluxo"),
 "zh": dict(nav=["简介", "功能", "工作原理", "图库", "技术栈", "许可"],
   sec=[("简介", "它解决的问题"), ("功能", "逐个模块介绍"), ("工作原理", "从输入到经过验证的结果"), ("图库", "真实界面与图片"),
        ("技术栈", "使用的技术"), ("快速开始", "在你的电脑上运行"), ("链接", "网站、验证与相关项目"), ("许可", "所有权与使用")],
   h=["✨ 简介", "⚡ 功能", "🔁 工作原理", "📸 图库", "🛠️ 技术栈", "🚀 快速开始", "🔗 链接", "📜 许可"],
   lic="{me} 为 {org} 开发的专有软件。**保留所有权利。** 如需授权或合作，请联系 **{mail}**。",
   priv="本仓库的源代码为私有。", by="作者", made="产自加那利群岛 🌴", flow="流程"),
 "pl": dict(nav=["CO TO JEST", "FUNKCJE", "JAK DZIAŁA", "GALERIA", "TECHNOLOGIA", "LICENCJA"],
   sec=[("CO TO JEST", "problem, który rozwiązuje"), ("FUNKCJE", "co robi, moduł po module"), ("JAK DZIAŁA", "od danych wejściowych do zweryfikowanego wyniku"), ("GALERIA", "prawdziwe ekrany i obrazy"),
        ("TECHNOLOGIA", "z czego jest zbudowany"), ("START", "uruchom na swoim komputerze"), ("LINKI", "strona, weryfikacja i powiązane projekty"), ("LICENCJA", "własność i użytkowanie")],
   h=["✨ Co to jest", "⚡ Funkcje", "🔁 Jak działa", "📸 Galeria", "🛠️ Technologia", "🚀 Start", "🔗 Linki", "📜 Licencja"],
   lic="Oprogramowanie własnościowe autorstwa {me} dla {org}. **Wszelkie prawa zastrzeżone.** W sprawie licencji lub współpracy napisz na **{mail}**.",
   priv="Kod źródłowy tego repozytorium jest prywatny.", by="Autor", made="Stworzone na Wyspach Kanaryjskich 🌴", flow="Przepływ"),
 "ru": dict(nav=["ЧТО ЭТО", "ФУНКЦИИ", "КАК РАБОТАЕТ", "ГАЛЕРЕЯ", "ТЕХНОЛОГИИ", "ЛИЦЕНЗИЯ"],
   sec=[("ЧТО ЭТО", "какую задачу решает"), ("ФУНКЦИИ", "что умеет, модуль за модулем"), ("КАК РАБОТАЕТ", "от входных данных до проверенного результата"), ("ГАЛЕРЕЯ", "реальные экраны и изображения"),
        ("ТЕХНОЛОГИИ", "на чём построено"), ("НАЧАЛО РАБОТЫ", "запусти на своём компьютере"), ("ССЫЛКИ", "сайт, проверка и связанные проекты"), ("ЛИЦЕНЗИЯ", "права и использование")],
   h=["✨ Что это", "⚡ Функции", "🔁 Как работает", "📸 Галерея", "🛠️ Технологии", "🚀 Начало работы", "🔗 Ссылки", "📜 Лицензия"],
   lic="Проприетарное ПО от {me} для {org}. **Все права защищены.** По вопросам лицензий и сотрудничества пиши на **{mail}**.",
   priv="Исходный код этого репозитория закрыт.", by="Автор", made="Сделано на Канарских островах 🌴", flow="Процесс"),
}
NAVK = ["what", "feat", "how", "gal", "stack", "lic"]
ANCH = ["a-what", "a-feat", "a-how", "a-gal", "a-stack", "a-lic"]
ME = f"[Maximiliano Olmos Sánchez]({LI})"


def fname(S, l):
    return "README.md" if l == S["main"] else f"README.{l}.md"


def lang_bar(S, cur):
    return '<p>' + " ".join(f'<a href="{fname(S, l)}"><img src="https://img.shields.io/badge/{up.quote(FLAG[l] + " " + n, safe="")}-{"00D9FF" if l == cur else "161B22"}?style=for-the-badge&labelColor=07132D" alt="{n}"></a>' for l, n in LANGS) + '</p>'


def svgs(S):
    K.OUT = S["ui"]; K.pulse()
    for l, _ in LANGS:
        t = S["t"][l]; c = C[l]
        K.hero_banner(f"hero-{l}.svg", S["imgs"], S["title"], t["s"], t["c"], kicker=t["k"], eq=S.get("eq", False), mascot=S.get("mascot"), focus=S.get("focus", "xMidYMid"))
        for n, lab, col in zip(NAVK, c["nav"], [K.CY, K.VI, K.SU, K.CY, K.VI, K.CO]):
            K.nav(f"{l}-{n}", lab, col)
        for i, (a, b) in enumerate(c["sec"]):
            K.section(f"section-{l}-{i+1}.svg", f"{i+1:02d}", a, b)
        K.stats(f"stats-{l}.svg", [(v, lab, col) for v, lab, col in zip(S["stat_vals"], t["stats"], [K.CY, K.VI, K.SU, K.CO])])
        K.ticker(f"ticker-{l}.svg", t["ticker"])
        K.pipeline(f"pipeline-{l}.svg", t["pipe"][0], t["pipe"][1])
        for i, (ic, ti, tx) in enumerate(t["cards"]):
            K.card(f"feature-{l}-{i+1}.svg", ic, ti, K.wrap(tx), [K.CY, K.VI, K.SU, K.CO, K.CY, K.VI][i])


    if os.path.exists("scripts/pitch_data.py"):
        import pitch_data, pitch_banner; pitch_banner.make(K, K.OUT, pitch_data.IMGS, pitch_data.PITCH, pitch_data.KICKER, getattr(pitch_data, "THEME", "default"))
def build(S, l):
    t = S["t"][l]; c = C[l]; U = S["ui"] + "/"; o = []; a = o.append

    def H(i, anchor=None):
        if anchor: a(f'\n<a id="{anchor}"></a>\n')
        a(f'\n<img src="{U}section-{l}-{i}.svg" alt="{c["sec"][i-1][0]}" width="100%">\n\n## {c["h"][i-1]}\n\n')

    a('<div align="center">\n\n' + lang_bar(S, l) + '\n\n')
    a(f'<img src="{U}hero-{l}.svg" alt="{" ".join(S["title"])}" width="100%">\n\n')
    a(" ".join(f'<a href="#{an}"><img src="{U}nav-{l}-{n}.svg" alt="{lab}" height="44"></a>' for n, an, lab in zip(NAVK, ANCH, c["nav"])) + "\n\n")
    a(f"<h3>{t['tag']}</h3>\n\n")
    if S.get("badges"):
        a(" ".join(f'<a href="{u}"><img src="{K.badge(t["links"][i], v, col, logo)}" alt="{t["links"][i]}"></a>' for i, (u, v, col, logo) in enumerate(S["badges"])) + "\n\n")
    a(f'<img src="{U}ticker-{l}.svg" alt="status" width="100%">\n<img src="{U}pulse.svg" alt="" width="100%">\n\n</div>\n')
    H(1, "a-what"); a(t["what"] + f'\n\n<img src="{U}stats-{l}.svg" alt="stats" width="100%">\n')
    H(2, "a-feat"); n = len(t["cards"])
    a("<table>\n" + "".join("<tr>" + "".join(f'<td width="50%"><img src="{U}feature-{l}-{j+1}.svg" width="100%"></td>' for j in (r, r + 1) if j < n) + "</tr>\n" for r in range(0, n, 2)) + "</table>\n")
    H(3, "a-how"); a(f'<img src="{U}pipeline-{l}.svg" alt="pipeline" width="100%">\n\n')
    for blk in t.get("extra", []):
        a(blk.strip() + "\n\n")
    if t.get("mermaid"):
        a("```mermaid\n" + t["mermaid"].strip() + "\n```\n")
    m = t.get("mer") or []
    if m: a("```mermaid\nflowchart LR\n" + "\n".join(f'  N{i}["{x}"]' for i, x in enumerate(m)) + "\n  " + " --> ".join(f"N{i}" for i in range(len(m))) + "\n" +
      "\n".join(f"  style N{i} fill:#0B1B3F,color:#fff,stroke:{['#00D9FF', '#873DFF', '#FFB52E', '#FF6B47', '#2BFF88', '#00D9FF', '#873DFF'][i % 7]}" for i in range(len(m))) + "\n```\n")
    if S.get("anim"): a(f'\n<div align="center"><img src="{S["anim"]}" alt="{" ".join(S["title"])}" width="100%"></div>\n')
    if S.get("gallery"):
        H(4, "a-gal"); g = S["gallery"]
        a("<table>\n" + "".join("<tr>" + "".join(f'<td width="50%"><img src="{g[j]}" alt="{t["gal"][j]}"><br><sub><b>{t["gal"][j]}</b></sub></td>' for j in (r, r + 1) if j < len(g)) + "</tr>\n" for r in range(0, len(g), 2)) + "</table>\n")
    H(5, "a-stack"); a('<p align="center">\n' + "\n".join(f'<img src="{K.badge(n_, mm, col, lg)}" alt="{n_}">' for n_, mm, col, lg in S["stack"]) + "\n</p>\n")
    H(6); a(("```bash\n" + S["cmd"] + "\n```\n\n" if S.get("cmd") else "") + "\n".join(f"{i+1}. {s}" for i, s in enumerate(t["steps"])) + "\n")
    if S.get("badges"): H(7); a("\n".join(f"- [{t['links'][i]}]({u})" for i, (u, *_r) in enumerate(S["badges"])) + "\n")
    H(8, "a-lic"); a(t["lic"].format(me=ME) if t.get("lic") else c["lic"].format(me=ME, org=S.get("org", "Island Crew Marketing"), mail=S.get("mail", "hola@islandcrew.es")) + ("\n\n> 🔒 " + c["priv"] if S.get("private") else "") + "\n")
    foot = f'<img src="{S["foot_img"]}" width="{S.get("foot_w", 160)}" alt="{" ".join(S["title"])}">\n\n' if S.get("foot_img") else ""
    a(f'\n<img src="{U}pulse.svg" alt="" width="100%">\n\n<div align="center">\n\n{foot}{c["by"]} **{ME}** · {S.get("org", "Island Crew Marketing")}<br>\n**{S.get("mail", "hola@islandcrew.es")}** · <b>{c["made"]}</b>\n\n</div>\n')
    return "".join(o)


def run(S):
    v = S["ui"].rsplit("/", 1)[0] + "/video.webp"
    if not S.get("anim") and os.path.exists(v): S["anim"] = v
    if S.get("appstore") and not any(b[0] == S["appstore"] for b in S.get("badges", [])):
        S["badges"] = list(S.get("badges", [])) + [(S["appstore"], "App Store", "0D96F6", "apple")]
        for t in S["t"].values():
            t["links"] = list(t["links"]) + ["App Store"]
    svgs(S)
    for l, _ in LANGS:
        open(fname(S, l), "w", encoding="utf-8").write(build(S, l))
    print(S["title"], "→ README completo en", len(LANGS), "idiomas")


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import readme_spec
    run(readme_spec.SPEC)
