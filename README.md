# Site da Equilibrium Multi

Site estático (HTML, CSS e JavaScript, sem dependências no navegador) da Equilibrium Multi Serviços de Saúde, para o GitHub Pages. Mesma base técnica do site da Cirmed e da Medvita, com a identidade visual do site atual da Equilibrium (Wix): turquesa e ciano do logo, faixa ciano sólida, quadro do formulário em azul com botão marinho e fonte Montserrat.

O rascunho anterior em React (setembro) está guardado no branch `rascunho-react`.

## Páginas

| Arquivo | Conteúdo |
| --- | --- |
| `servicos.html` | Serviços: quem atendemos, o que a Equilibrium faz, montar equipe (8 profissionais + especialidades) pelo WhatsApp, etapas e licitações |
| `index.html` | Por enquanto leva para `servicos.html` |
| `404.html` | Página não encontrada |

## O que a Equilibrium faz

Terceirização e gestão de profissionais de saúde: médicos de várias especialidades e equipes multiprofissionais (enfermeiros, técnicos de enfermagem, fisioterapeutas, psicólogos, fonoaudiólogos, nutricionistas, dentistas e outros), para hospitais públicos e privados, prefeituras, secretarias de saúde, organizações sociais e unidades de saúde em todo o Brasil. Mesma proposta comercial da Cirmed e da Medvita, com texto e identidade próprios.

## Como editar

Edite o `build.py` e rode `python3 build.py`. Não edite os `.html` direto.

- **Contato:** `WA_NUMBER`, `WA_SHOW` e `EMAIL` no topo do `build.py` e `WHATSAPP` em `js/forms.js`.
- **Marcas [CONFIRMAR]:** geradas pela função `confirmar()`.

## Pendências ([CONFIRMAR] no site)

- Telefone/WhatsApp. Está o (11) 93738-4304, do site atual no Wix. Também já apareceram (11) 96722-8000, (11) 97051-7705 e (11) 91342-8293.
- CNPJ.
- Nome e registro do responsável técnico.

## Créditos

Ilustrações 3D: Fluent Emoji, da Microsoft (MIT, ver `assets/3d/LICENSE.txt`), recoloridas para o turquesa. Fonte Montserrat (OFL). Logo oficial da Equilibrium Multi.
