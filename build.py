#!/usr/bin/env python3
"""Gera o site da Equilibrium Multi no mesmo visual do site atual (Wix).

Visual do site atual: logo centralizado no topo, foto da equipe com o quadro azul de "Fale Conosco"
por cima, faixa ciano com título branco centralizado, textos em azul ao lado de uma foto grande,
rodapé com o logo e os contatos. Fonte Nunito Sans (parecida com a Avenir do Wix).

Uso:  python3 build.py
Não edite os .html direto: o próximo build sobrescreve.
Tudo o que ainda precisa de confirmação aparece no site com a marca [CONFIRMAR] (função `confirmar`).
"""
import json, pathlib, datetime, html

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
    return f'<mark class="confirmar">[{texto}]</mark>'

NEW_TAB = '<span class="sr-only"> (abre em nova aba)</span>'

LOGO = ('<picture><source type="image/webp" srcset="assets/logo-210.webp 210w, assets/logo-420.webp 420w" sizes="{s}">'
        '<img src="assets/logo-210.png" srcset="assets/logo-210.png 210w, assets/logo-420.png 420w" sizes="{s}" width="210" height="159" alt="{a}"{l}></picture>')

def page(slug, title, desc, body, noindex=False):
    url = f"{SITE_URL}/{slug}"
    ld = ""
    if slug == "servicos.html":
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "Organization", "name": NOME,
            "alternateName": "Equilibrium Multi", "url": f"{SITE_URL}/", "logo": f"{SITE_URL}/assets/logo-420.png",
            "email": EMAIL, "areaServed": "BR"}, ensure_ascii=False) + "</script>"
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    if slug == "404.html":
        robots += '<base href="/equilibrium-site/">'
    out = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{robots}
<meta name="theme-color" content="#FFFFFF">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/og-equilibrium.jpg">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="preload" href="fonts/nunito-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/nunito-sans-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/equilibrium.css">
{ld}<script src="js/forms.js" defer></script>
</head>
<body>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <a class="topo-logo" href="servicos.html">{LOGO.format(s="210px", a="Equilibrium Multi Serviços de Saúde", l="")}</a>
</header>
<main id="conteudo" tabindex="-1">
{body}
</main>
<footer class="rodape" id="contato">
  <div class="rodape-in">
    <div class="rodape-logo">{LOGO.format(s="210px", a="Equilibrium Multi Serviços de Saúde", l=' loading="lazy"')}</div>
    <div class="rodape-contato">
      <h2>Fale Conosco</h2>
      <p><b>E-mail:</b> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
      <b>Telefone:</b> <a href="{WA}" target="_blank" rel="noopener noreferrer">{WA_SHOW}{NEW_TAB}</a> {confirmar()}</p>
      <p class="rodape-legal">Responsável técnico: {confirmar("CONFIRMAR nome e registro")} · CNPJ {confirmar()}<br>
      © <span>{datetime.date.today().year}</span> {NOME}</p>
    </div>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Falar pelo WhatsApp">WhatsApp{NEW_TAB}</a>
</body>
</html>
'''
    (ROOT / slug).write_text(out, encoding="utf-8")

# =====================================================================
# Serviços
# =====================================================================
PROFS = ["Médicos", "Enfermeiros", "Técnicos de enfermagem", "Fisioterapeutas",
         "Psicólogos", "Fonoaudiólogos", "Nutricionistas", "Dentistas"]
checks = "".join(f'<label><input type="checkbox" value="{p}" data-label="Profissionais"> {p}</label>' for p in PROFS)

SERVICOS = [
    ("Médicos", "Clínicos, plantonistas e especialistas para a sua unidade. Cobrimos de um plantão avulso ou das férias de alguém até a escala inteira do mês."),
    ("Equipe multiprofissional", "Enfermeiros, técnicos de enfermagem, fisioterapeutas, psicólogos, fonoaudiólogos, nutricionistas, dentistas e outros profissionais de saúde, contratados e acompanhados pela Equilibrium."),
    ("Gestão da escala", "A escala chega pronta. Trocas de plantão e faltas ficam por nossa conta, para a unidade não ficar descoberta."),
    ("Gestão de unidades", "Cuidamos do quadro de pessoal e da rotina da unidade junto com a direção, do primeiro dia ao fim do contrato."),
]
CLIENTES = "Hospitais públicos e privados, prefeituras, secretarias de saúde, organizações sociais e demais unidades de saúde, em qualquer estado do Brasil."
ETAPAS = [("Contato", "você conta o que a unidade precisa."), ("Proposta", "profissionais, turnos e valores por escrito."),
          ("Início", "equipe apresentada e escala publicada."), ("Acompanhamento", "faltas cobertas e ajustes durante todo o contrato.")]

page("servicos.html",
 "Serviços | Equilibrium Multi Serviços de Saúde",
 "Terceirização e gestão de médicos e equipes multiprofissionais para hospitais públicos e privados, prefeituras, secretarias de saúde e organizações sociais em todo o Brasil.",
 f'''<section class="capa" aria-labelledby="fale-titulo">
  <picture class="capa-foto"><source type="image/webp" srcset="assets/img/equipe-960.webp 960w, assets/img/equipe-1920.webp 1920w" sizes="100vw"><img src="assets/img/equipe-1920.jpg" width="1920" height="1280" alt="Equipe de profissionais de saúde de jaleco, sorrindo." fetchpriority="high"></picture>
  <div class="capa-in">
    <div class="fale">
      <form class="fale-box" data-whatsapp-form="instituicao" data-number="{WA_NUMBER}" novalidate>
        <h1 class="fale-titulo" id="fale-titulo">Fale Conosco</h1>
        <p class="fale-sub">Diga quem a sua unidade precisa e a mensagem sai pronta no WhatsApp.</p>
        <fieldset class="picks"><legend>Profissionais *</legend><div class="fale-checks">{checks}</div></fieldset>
        <label for="f-esp">Especialidades ou outros profissionais</label><input id="f-esp" maxlength="160" placeholder="Ex.: pediatria, anestesia" data-label="Especialidades e outros">
        <label for="f-inst">Instituição *</label><input id="f-inst" autocomplete="organization" required maxlength="160" data-label="Instituição">
        <label for="f-cid">Cidade e estado *</label><input id="f-cid" required maxlength="120" data-label="Cidade">
        <label for="f-nome">Nome *</label><input id="f-nome" autocomplete="name" required maxlength="120" data-label="Nome">
        <label for="f-msg">Mensagem</label><textarea id="f-msg" maxlength="1200" placeholder="Digite aqui sua mensagem" data-label="Mensagem"></textarea>
        <button type="submit" disabled>Enviar</button>
        <div class="form-result" data-form-result hidden><p role="status"></p><a href="{WA}" target="_blank" rel="noopener noreferrer">Abrir no WhatsApp{NEW_TAB}</a></div>
      </form>
    </div>
  </div>
</section>

<section class="faixa" aria-labelledby="serv-titulo">
  <h2 id="serv-titulo">Nossos Serviços</h2>
  <p>Somos uma empresa de terceirização e gestão de profissionais de saúde. Levamos médicos de diversas especialidades e equipes multiprofissionais para hospitais, prefeituras e unidades de saúde de todo o Brasil, e acompanhamos o trabalho de perto durante todo o contrato.</p>
</section>

<section class="duas" aria-label="O que fazemos">
  <div class="duas-texto">
    {"".join(f"<h3>{t}:</h3><p>{p}</p>" for t, p in SERVICOS)}
    <h3>Quem atendemos:</h3><p>{CLIENTES}</p>
  </div>
  <picture class="duas-foto"><source type="image/webp" srcset="assets/img/profissional-700.webp 700w, assets/img/profissional-1200.webp 1200w" sizes="(max-width: 820px) 100vw, 50vw"><img src="assets/img/profissional-1200.webp" width="1200" height="874" alt="Profissional de saúde de jaleco e estetoscópio, sorrindo." loading="lazy"></picture>
</section>

<section class="faixa faixa-baixa" aria-labelledby="como-titulo">
  <h2 id="como-titulo">Como Funciona</h2>
  <ol class="etapas">{"".join(f"<li><b>{t}:</b> {p}</li>" for t, p in ETAPAS)}</ol>
  <p class="edital">Edital aberto? Envie para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</section>
''')

# Por enquanto o site tem só a página de serviços: o início leva para ela.
(ROOT / "index.html").write_text(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><title>Equilibrium Multi Serviços de Saúde</title>
<meta http-equiv="refresh" content="0; url=servicos.html"><link rel="canonical" href="{SITE_URL}/servicos.html"></head>
<body><p><a href="servicos.html">Ver os serviços da Equilibrium Multi</a></p></body></html>
''', encoding="utf-8")

page("404.html", "Página não encontrada | Equilibrium Multi", "Esta página não existe ou mudou de endereço.",
 '''<section class="faixa" style="min-height:50vh"><h2>Página não encontrada</h2><p><a class="faixa-link" href="servicos.html">Ver os serviços da Equilibrium</a></p></section>''',
 noindex=True)

today = datetime.date.today().isoformat()
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE_URL}/servicos.html</loc><lastmod>{today}</lastmod></url></urlset>\n')
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
print("ok")
