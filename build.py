#!/usr/bin/env python3
"""Gera o site da Equilibrium Multi a partir das partes comuns.

Mesma base técnica do site da Cirmed (e da Medvita), com a identidade do site atual da Equilibrium:
turquesa e ciano do logo, faixas sólidas em ciano, quadro de formulário azul e botão marinho, Montserrat.

Uso:  python3 build.py
Não edite os .html direto: o próximo build sobrescreve.
Tudo o que ainda precisa de confirmação aparece no site com a marca [CONFIRMAR] (função `confirmar`).
"""
import json, pathlib, datetime, html
from urllib.parse import urlparse

SITE_URL = "https://dudugomes-student.github.io/equilibrium-site"   # sem barra no fim

# [CONFIRMAR] telefone/WhatsApp. Números já vistos: (11) 93738-4304 (site atual no Wix),
# (11) 96722-8000 e (11) 97051-7705 (rascunho de setembro), (11) 91342-8293 (posts do Instagram).
WA_NUMBER = "5511937384304"
WA_SHOW = "(11) 93738-4304"
WA = f"https://wa.me/{WA_NUMBER}"
EMAIL = "contato@equilibriummulti.com.br"
NOME = "Equilibrium Multi Serviços de Saúde"

ROOT = pathlib.Path(__file__).parent
esc = html.escape

def confirmar(texto="CONFIRMAR"):
    """Marca visível do que ainda falta confirmar antes de publicar no domínio oficial."""
    return f'<mark class="confirmar">[{texto}]</mark>'

# ---------- ícones de interface (traço arredondado, 24x24) ----------
I = {
    "wa": '<path d="M4 19.5 5.3 15.6A8 8 0 1 1 8.6 18.8Z"/><path d="M9 10.5h6M9 13.5h4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 8h16M4 16h16"/>',
    "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
}
def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

NEW_TAB = '<span class="sr-only"> (abre em nova aba)</span>'
def wa_btn(label="Falar no WhatsApp", cls="btn btn-primary"):
    return f'<a class="{cls}" href="{WA}" target="_blank" rel="noopener noreferrer">{icon("wa")}<span>{label}</span>{NEW_TAB}</a>'

def stroke(word):
    """Palavra-chave em azul com o traço que se desenha embaixo."""
    return (f'<span class="stroke">{word}<svg viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true">'
            '<path class="draw" pathLength="1" style="--delay:.5s;--dur:1.1s" d="M2 6.5C26 2.5 62 8.5 98 4"/></svg></span>')

# ---------- ilustrações 3D (assets/3d) ----------
SIZES = {}
def img3d(name, alt="", cls="art3d", eager=False):
    from PIL import Image
    if name not in SIZES:
        SIZES[name] = Image.open(ROOT / "assets" / "3d" / f"{name}.webp").size
    w, h = SIZES[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    alt_attr = f'alt="{esc(alt)}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" src="assets/3d/{name}.webp" width="{w}" height="{h}" {alt_attr} {load}>'

def float3d(name, cls="", depth=0.3, delay=0.0):
    return (f'<span class="float {cls}" data-depth="{depth}" style="--fd:{delay:.2f}s">'
            f'{img3d(name, cls="float-img")}</span>')

PATHS = '<div class="paths-bg" data-paths aria-hidden="true"></div>'
DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
        '<linearGradient id="traco" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0FDAE3"/>'
        '<stop offset="1" stop-color="#007BAD"/></linearGradient></defs></svg>')


FAIXA = [("estetoscopio", "Medicina"), ("curativo", "Enfermagem"), ("osso", "Fisioterapia"), ("pensamento", "Psicologia"),
         ("conversa", "Fonoaudiologia"), ("maca", "Nutrição"), ("dente", "Odontologia"), ("maos", "Gestão de equipes")]
def marquee():
    row = "".join(f'<li>{img3d(n, cls="mq-img")}<span>{t}</span></li>' for n, t in FAIXA)
    return (f'<div class="marquee" aria-label="Áreas"><ul class="mq-track">{row}</ul>'
            f'<ul class="mq-track" aria-hidden="true">{row}</ul></div>')

NAV = [("#servicos", "Serviços"), ("#equipe", "Montar equipe"), ("#quem", "Quem atendemos"), ("#contato", "Contato")]

BRAND = ('<span class="brand-lockup"><picture><source type="image/webp" srcset="assets/logo-48.webp 58w, assets/logo-96.webp 116w" sizes="58px">'
         '<img src="assets/logo-48.png" srcset="assets/logo-48.png 58w, assets/logo-96.png 116w" sizes="58px" width="58" height="48" alt=""></picture>'
         '<span class="brand-words"><strong>EQUILIBRIUM MULTI</strong><small>SERVIÇOS DE SAÚDE</small></span></span>')

def header():
    items = "".join(f'<li><a href="servicos.html{h}">{t}</a></li>' for h, t in NAV)
    return f'''<header class="site-header">
  <div class="wrap header-bar">
    <a class="brand" href="servicos.html" aria-label="Equilibrium Multi Serviços de Saúde: início">{BRAND}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu-principal" aria-label="Abrir menu">{icon("menu", "icon i-open")}{icon("close", "icon i-close")}</button>
    <nav class="nav" id="menu-principal" aria-label="Principal">
      <ul class="nav-list">{items}</ul>
      {wa_btn("WhatsApp", "btn btn-primary header-cta")}
    </nav>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer" id="contato">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/logo-96.png" width="116" height="96" alt="" loading="lazy">
        <p><strong>Equilibrium Multi</strong><br>Médicos e equipes de saúde para instituições de todo o Brasil.</p>
      </div>
      <div>
        <h2>Fale conosco</h2>
        <ul>
          <li><a href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp {WA_SHOW}{NEW_TAB}</a> {confirmar()}</li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
      <div>
        <h2>Nesta página</h2>
        <ul>{"".join(f'<li><a href="servicos.html{h}">{t}</a></li>' for h, t in NAV[:3])}</ul>
      </div>
    </div>
    <div class="legal">
      <span>© <span data-year>{datetime.date.today().year}</span> {NOME} · CNPJ {confirmar()}</span>
      <span>Responsável técnico: {confirmar("CONFIRMAR nome e registro")}</span>
    </div>
  </div>
</footer>
<nav class="mobile-bar" aria-label="Atalhos">
  {wa_btn("WhatsApp")}
  <a class="btn btn-outline" href="servicos.html#equipe"><span>Montar equipe</span></a>
</nav>'''

def page(slug, title, desc, body, scripts=("main", "paths-bg", "motion"), noindex=False):
    url = f"{SITE_URL}/{slug}"
    js = "".join(f'<script src="js/{s}.js" defer></script>' for s in scripts)
    ld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": NOME,
        "alternateName": "Equilibrium Multi", "url": f"{SITE_URL}/", "logo": f"{SITE_URL}/assets/logo-192.png",
        "email": EMAIL, "areaServed": "BR"}, ensure_ascii=False) + "</script>" if slug == "servicos.html" else ""
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    if slug == "404.html":
        robots += f'<base href="{urlparse(SITE_URL).path.rstrip("/")}/">'
    out = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>document.documentElement.classList.add('js');try{{if(sessionStorage.getItem('equilibrium-nav')==='1'&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('arriving');}}sessionStorage.removeItem('equilibrium-nav')}}catch(e){{}}</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{robots}
<meta name="theme-color" content="#FFFFFF">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/logo-192.png">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="preload" href="fonts/montserrat-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/montserrat-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/equilibrium.css">
{ld}{js}
</head>
<body>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<div class="curtain" aria-hidden="true"><div class="curtain-panel"><span class="curtain-badge"><img src="assets/logo-192.png" width="232" height="192" alt=""></span><span class="curtain-line"></span></div></div>
<div class="progress" aria-hidden="true"></div>
{DEFS}
{header()}
<main id="conteudo" tabindex="-1">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    (ROOT / slug).write_text(out, encoding="utf-8")

def form_result():
    return (f'<div class="form-result" data-form-result hidden><p role="status"></p>'
            f'<a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">{icon("wa")}<span>Abrir no WhatsApp</span>{NEW_TAB}</a></div>')

def cta(title_html, text, button=None):
    button = button or wa_btn("Falar no WhatsApp", "btn btn-white")
    return f'''<section class="section" aria-labelledby="cta-title"><div class="wrap">
  <div class="cta reveal">{PATHS.replace('paths-bg', 'paths-bg paths-light')}
    <h2 class="title" id="cta-title">{title_html}</h2>
    <p class="lede">{text}</p>
    <div class="btn-row">{button}</div>
  </div>
</div></section>'''

def form_result():
    return (f'<div class="form-result" data-form-result hidden><p role="status"></p>'
            f'<a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">{icon("wa")}<span>Abrir no WhatsApp</span>{NEW_TAB}</a></div>')

TURNOS = '''<div class="field full"><fieldset><legend>Turnos</legend><div class="options">
        <label><input type="checkbox" value="Dia" data-label="Turnos"> Dia</label>
        <label><input type="checkbox" value="Noite" data-label="Turnos"> Noite</label>
        <label><input type="checkbox" value="Fim de semana" data-label="Turnos"> Fim de semana</label>
      </div></fieldset></div>'''


# =====================================================================
# Serviços
# =====================================================================
PICKS = [("estetoscopio", "Médicos"), ("curativo", "Enfermeiros"), ("prancheta", "Técnicos de enfermagem"),
         ("osso", "Fisioterapeutas"), ("pensamento", "Psicólogos"), ("conversa", "Fonoaudiólogos"),
         ("maca", "Nutricionistas"), ("dente", "Dentistas")]
picker = "".join(
    f'<label class="pick"><input type="checkbox" name="prof" value="{t}" data-label="Profissionais"><span>{img3d(n, cls="pick-img")}{t}</span></label>'
    for n, t in PICKS)

SERVICOS = [("estetoscopio", "Médicos", "Clínicos, plantonistas e especialistas. Um plantão, a cobertura de férias ou a escala inteira."),
            ("curativo", "Equipe multiprofissional", "Enfermeiros, técnicos de enfermagem, fisioterapeutas, psicólogos, fonoaudiólogos, nutricionistas e dentistas."),
            ("calendario", "Gestão da escala", "A escala sai pronta. Trocas e faltas ficam por conta da Equilibrium."),
            ("hospital", "Gestão de unidades", "O quadro de pessoal e a rotina da unidade acompanhados de perto.")]
def service_tiles():
    return '<div class="tiles">' + "".join(
        f'<article class="tile{" tile-blue" if i == 1 else ""} reveal" data-tilt style="--d:{i*0.08:.2f}s"><span class="tile-art">{img3d(n)}</span><h3>{t}</h3><p>{p}</p></article>'
        for i, (n, t, p) in enumerate(SERVICOS)) + "</div>"

CLIENTES = ["Hospitais públicos", "Hospitais privados", "Prefeituras", "Secretarias de saúde",
            "Organizações sociais", "UPAs e UBS", "Demais unidades de saúde"]

STEPS = [("Contato", "Você conta o que a unidade precisa."), ("Proposta", "Profissionais, turnos e valores por escrito."),
         ("Início", "Equipe apresentada e escala publicada."), ("Acompanhamento", "Faltas cobertas e ajustes durante o contrato.")]

page("servicos.html",
 "Serviços | Equilibrium Multi Serviços de Saúde",
 "Terceirização e gestão de médicos e equipes multiprofissionais para hospitais públicos e privados, prefeituras, secretarias de saúde e organizações sociais em todo o Brasil.",
 f'''<section class="page-hero page-hero-split" aria-labelledby="hero-title">{PATHS}<div class="wrap split">
  <div>
    <p class="kicker">Terceirização e gestão de profissionais de saúde</p>
    <h1 class="display" id="hero-title" data-draw>Sua unidade com a {stroke("equipe completa")}</h1>
    <p class="lede">A Equilibrium seleciona, coloca e acompanha médicos e profissionais de saúde em hospitais, prefeituras e organizações sociais de todo o país.</p>
    <div class="btn-row">{wa_btn()}<a class="btn btn-outline" href="#equipe"><span>Montar equipe</span>{icon("arrow")}</a></div>
  </div>
  <figure class="hero-cluster" aria-hidden="true">{float3d("hospital", "c-main", 0.25)}{float3d("estetoscopio", "c-a", 0.55, 0.5)}{float3d("calendario", "c-b", 0.45, 1.1)}{float3d("curativo", "c-c", 0.7, 1.7)}</figure>
</div></section>

<section class="band-cyan" id="quem" aria-labelledby="quem-title"><div class="wrap">
  <h2 class="title reveal" id="quem-title">Quem atendemos</h2>
  <p class="lede reveal">Instituições públicas e privadas, em qualquer estado do Brasil.</p>
  <ul class="chips chips-cyan reveal">{"".join(f"<li>{c}</li>" for c in CLIENTES)}</ul>
</div></section>

<section class="section" id="servicos" aria-labelledby="serv-title"><div class="wrap">
  <div class="section-head reveal"><p class="kicker">Serviços</p><h2 class="title" id="serv-title">O que a Equilibrium <span class="blue">faz por você</span></h2></div>
  {service_tiles()}
</div></section>

<section class="band-navy band-thin" aria-label="Áreas">{marquee()}</section>

<section class="section section-sky" id="equipe" aria-labelledby="equipe-title"><div class="wrap">
  <div class="section-head reveal">
    <p class="kicker">Monte sua equipe</p>
    <h2 class="title" id="equipe-title">Do que a sua unidade <span class="blue">precisa?</span></h2>
  </div>
  <form class="team-builder" data-whatsapp-form="instituicao" data-number="{WA_NUMBER}" data-team novalidate>
    <fieldset class="picks picks-8"><legend class="sr-only">Profissionais</legend>{picker}</fieldset>
    <div class="team-side team-side-cyan">
      <p class="team-side-title">Fale conosco</p>
      <div class="team-summary" aria-live="polite">
        <p class="team-big" data-team-count>0</p>
        <p data-team-text>Escolha um ou mais profissionais.</p>
      </div>
      <div class="field"><label for="h-esp">Especialidades ou outros profissionais (opcional)</label><input id="h-esp" name="especialidades" maxlength="160" placeholder="Ex.: pediatria, anestesia, farmacêutico" data-label="Especialidades e outros"></div>
      {TURNOS}
      <div class="field"><label for="h-tipo">Tipo de instituição</label><select id="h-tipo" name="tipo" required data-label="Tipo de instituição"><option value="">Escolha</option><option>Hospital público</option><option>Hospital privado</option><option>Prefeitura ou secretaria de saúde</option><option>Organização social</option><option>UPA, UBS ou outra unidade</option><option>Outra</option></select></div>
      <div class="field"><label for="h-inst">Instituição</label><input id="h-inst" name="instituicao" autocomplete="organization" required maxlength="160" data-label="Instituição"></div>
      <div class="field"><label for="h-cidade">Cidade e estado</label><input id="h-cidade" name="cidade" required maxlength="120" placeholder="Ex.: Osasco (SP)" data-label="Cidade"></div>
      <div class="field"><label for="h-nome">Seu nome</label><input id="h-nome" name="nome" autocomplete="name" required maxlength="120" data-label="Nome"></div>
      <button class="btn btn-navy" type="submit" disabled>{icon("wa")}<span>Enviar pedido</span></button>
      <p class="hint">Sem dados de pacientes. Nada fica guardado no site.</p>
      {form_result()}
    </div>
  </form>
</div></section>

<section class="section" aria-labelledby="como-title"><div class="wrap">
  <div class="section-head reveal"><p class="kicker">Como funciona</p><h2 class="title" id="como-title">Do primeiro contato à <span class="blue">escala rodando</span></h2></div>
  <ol class="steps">{"".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in STEPS)}</ol>
</div></section>

{cta('Edital <span class="blue">aberto?</span>', f"Mande o edital para {EMAIL} que a Equilibrium prepara a proposta.", f'<a class="btn btn-white" href="mailto:{EMAIL}">{icon("mail")}<span>Enviar e-mail</span></a>')}
''', scripts=("main", "paths-bg", "motion", "forms"))

# Por enquanto o site tem só a página de serviços: o início leva para ela.
(ROOT / "index.html").write_text(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><title>Equilibrium Multi Serviços de Saúde</title>
<meta http-equiv="refresh" content="0; url=servicos.html"><link rel="canonical" href="{SITE_URL}/servicos.html"></head>
<body><p><a href="servicos.html">Ver os serviços da Equilibrium Multi</a></p></body></html>
''', encoding="utf-8")

page("404.html",
 "Página não encontrada | Equilibrium Multi",
 "Esta página não existe ou mudou de endereço.",
 f'''<section class="page-hero page-hero-split" aria-labelledby="hero-title" style="min-height:60vh">{PATHS}<div class="wrap split">
  <div>
    <p class="kicker">Erro 404</p>
    <h1 class="display" id="hero-title" data-draw>Página {stroke("não encontrada")}</h1>
    <div class="btn-row"><a class="btn btn-primary" href="servicos.html"><span>Ver os serviços</span></a></div>
  </div>
  <figure class="hero-cluster" aria-hidden="true">{float3d("lupa", "c-main", 0.3)}{float3d("pensamento", "c-a", 0.6, 0.7)}</figure>
</div></section>
''', noindex=True)

today = datetime.date.today().isoformat()
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE_URL}/servicos.html</loc><lastmod>{today}</lastmod></url></urlset>\n')
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
print("ok")
