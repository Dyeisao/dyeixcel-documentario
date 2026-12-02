# PADRAO — Excel History

Criado uma única vez (2026-12-02) a partir do vídeo base e do roteiro aprovado. **A partir daqui, consultar só este arquivo.** Não refazer a análise do vídeo base.

---

## 1. Formato

- Documentário narrado (voz off), 16:9, 1920×1080, 30 fps, H.264 CRF 18 + AAC 192k, `+faststart`.
- Duração alvo: **17:30** (faixa aceitável 17:00–18:00). Teste em 720p antes do final.
- PT-BR. Narração contínua, trilha sempre presente, legenda queimada.
- Referência de estilo: https://youtu.be/LkVrYKmE4jU (documentário Academia do Código sobre Delphi, 48 min) — mesma *estrutura*, não mesma duração.

## 2. Os 10 capítulos (estrutura fixa — nunca criar outro)

| # | Pasta | Assunto | Tempo alvo |
|---|---|---|---|
| 1 | `cap01_abertura` | Gancho: o quadro apagado (Harvard, 1978) + título "O EXCEL NÃO NASCEU PRA GANHAR" | 0:00–1:00 (60 s) |
| 2 | `cap02_visicalc` | VisiCalc, Bricklin + Frankston, o killer app do Apple II (1979–83) | 1:00–3:15 (135 s) |
| 3 | `cap03_lotus` | Lotus 1-2-3 e Mitch Kapor, o rei do DOS (1983–87) | 3:15–5:30 (135 s) |
| 4 | `cap04_excel_mac` | Multiplan, Odyssey, 1985: Excel no Mac com Jobs e Gates (1982–85) | 5:30–9:30 (240 s) |
| 5 | `cap05_windows` | A vingança: Excel 2.05/3.0/4.0 e a morte do Lotus (1987–2013) | 9:30–11:30 (120 s) |
| 6 | `cap06_brasil` | **Excel no Brasil** — Microsoft Brasil (25/01/1989), Savastano e a comunidade | 11:30–13:00 (90 s) |
| 7 | `cap07_clippy` | Clippy, a lição do que o usuário não pediu (1997–2001) | 13:00–14:00 (60 s) |
| 8 | `cap08_ribbon` | 2007: Ribbon, .xlsx e a traição que salvou o produto | 14:00–15:15 (75 s) |
| 9 | `cap09_linguagem` | Power Query, LAMBDA (Turing-completo), Python in Excel, Copilot | 15:15–16:15 (60 s) |
| 10 | `cap10_provocacao` | Por que o Excel ganhou + **provocação final obrigatória** + CTA | 16:15–17:30 (75 s) |

Regras desta tabela:
- São **10 pastas** e só 10. O capítulo Brasil é o nº 6.
- Renomeações a fazer (ficaram com o nome do roteiro antigo): `cap06_clippy` → `cap07_clippy`; `cap09_python` → `cap09_linguagem`; apagar `cap07_maturidade` (placeholder).
- Os tempos são **alvo**: os tempos reais saem dos blocos de narração por capítulo. Regra: soma dos tempos reais = duração final do vídeo, e o marcador de capítulo do YouTube = início de cada seção.
- Marcadores de capítulo saem em `render/capitulos.txt` no formato `00:11:30 CAPÍTULO 6 — EXCEL NO BRASIL`.

## 3. Visual

- Linguagem: fotografia de arquivo + recriações gráficas próprias (quadro-negro, timeline, cards de título). Ken Burns (zoompan 1.00→1.15) em cada imagem, corte entre cenas.
- Imagem nunca é "fundo": cada cena tem uma informação (tela real, foto de pessoa, diagrama).
- **Imagens reais obrigatórias** por capítulo: tela do VisiCalc; tela do Lotus 1-2-3 em DOS; Excel 1.0 no Mac; Excel 2.05/3.0 no Windows; Ribbon 2007; Clippy; foto de Bricklin, Frankston, Kapor, Simonyi, Jobs/Gates; fotos públicas dos MVPs do capítulo 6. Nada de placeholder.
- Fotos de pessoas: só imagem pública daquela pessoa, com nome na tela.
- Cards/lower thirds: barra superior de 230 px em preto 50%, barra de acento verde à esquerda (6 px), nome em Barlow SemiBold 52, descritivo em Barlow Regular 32.
- Cor: verde planilha **#217346** (acento), fundo grafite **#111315**, texto **#F0F2F0**.
- Marcas de terceiro nunca em posição que sugira parceria.
- **Zero marca AID** (DECISOES 1.4).

## 4. Tipografia

- Título/capa: **Bebas Neue**. Corpo/lower thirds/legendas: **Barlow** (Regular/Medium/SemiBold/Condensed-Bold). Já em `assets/fontes/`.

## 5. Legendas

- Queimadas no vídeo (não track separada). Estilo `Base`: Barlow SemiBold 46, contorno 3,4, borda inferior 58 px, máx. 2 linhas, quebra equilibrada.
- Estilo `Capitulo`: Barlow SemiBold 64, negrito, entra no início de cada capítulo.
- `render/legendas.ass` é gerado a partir do SRT sincronizado com a narração final (`assets/audio/narracao_final.srt`).

## 6. Voz

- Só XTTS v2 local no Dell 2014 (pipeline em DECISOES 3.1). Blocos ≤190 chars terminando com "...".
- Pós-processo obrigatório: `highpass=f=90` → `arnndn` (RNN) → `loudnorm=I=-16:TP=-1.5:LRA=11`.
- Ritmo: 145 wpm; `[pausa]` = 0,6 s; `[corte seco]` = sem fade.

## 7. Música

- Lo-fi contínua sob a voz, **nunca acima de −22 dB**, com duck leve na fala.
- Estrutura: lo-fi constante (caps 1–5), leve entrada de percussão (cap 5–6), recuo no cap 7, subida para o cap 10, **silêncio total no corte da provocação** e volta mínima no CTA.
- Qualquer trilha usada precisa de origem/licença registrada em `DECISOES.md`.

## 8. Fecho (obrigatório, palavra por palavra)

> "E agora, com IA, como vai sobreviver o Excel? Deixe seu comentário."

CTA de canal (sem AID): inscrever-se, comentar qual decisão tomaria diferente, compartilhar com quem vive de planilha.

## 9. Nada fora do padrão

Se algo não estiver coberto aqui → perguntar ao dono antes de inventar.
