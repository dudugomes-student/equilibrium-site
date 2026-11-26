# Site da Equilibrium Multi

Site estático (HTML, CSS e um JavaScript pequeno) da Equilibrium Multi Serviços de Saúde, para o GitHub Pages. Segue o mesmo visual do site atual da Equilibrium no Wix: logo centralizado, foto da equipe com o quadro azul de "Fale Conosco", faixa ciano com título branco, textos em azul ao lado de foto grande e rodapé com logo e contatos. Fonte Nunito Sans, parecida com a Avenir do Wix.

O rascunho anterior em React (setembro) está guardado no branch `rascunho-react`.

## Páginas

| Arquivo | Conteúdo |
| --- | --- |
| `servicos.html` | Serviços: Fale Conosco (pedido de profissionais pelo WhatsApp), Nossos Serviços, o que fazemos, quem atendemos, como funciona e editais |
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

- A foto da profissional (`assets/img/profissional-*`) é do banco de imagens do Wix, usada no site atual. A licença do Wix vale para sites no Wix: trocar por foto própria ou de banco licenciado antes do domínio oficial.

## Créditos

Logo e foto da equipe tirados do site atual da Equilibrium. Fonte Nunito Sans (OFL).
