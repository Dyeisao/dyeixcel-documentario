# DECISOES — Excel History

Registro único de tudo que foi **decidido pelo dono** (ou corrigido por ele). Fonte: `messages.html` + sessões seguintes.
Data da última revisão: **2026-12-02**.
Regra: se não estiver aqui, em `AGENTS.md` ou em `ROTEIRO.md`, **não foi decidido** — perguntar antes de agir.
Nunca pergunte de novo nada que já esteja escrito aqui.

---

## 1. Identidade e destino

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 1.1 | Canal | **DyeiXcel** (dicas/planilhas PT-BR). Público-alvo: quem usa/trabalha com Excel no Brasil. | pedido inicial |
| 1.2 | Nome do projeto | **Excel History** (pasta única `D:\AIDSoluções\DyeiXcel\Youtube\Historia\`). | AGENTS.md |
| 1.3 | Repositório | `https://github.com/Dyeisao/dyeixcel-documentario` — remoto único `origin`. Ainda **vazio**. | pedido inicial |
| 1.4 | **Zero AID no vídeo** | Nada de marca AID, link AID, produto AID ou comunidade AID dentro do vídeo. Erro já cometido pelo agente e **corrigido pelo dono** ("Porque colocou coisa da AID? Esse conteúdo é do canal DyeiXcel"). Vale para imagem, legenda, narração, tela final e música. | `messages.html` L21507 |
| 1.5 | CTA do vídeo | CTA de canal apenas: inscrever, comentar, compartilhar. **Sem link AID.** O link comunitário AID, se existir, nunca vai no vídeo. | decorre de 1.4 |
| 1.6 | Publicar | Só depois de aprovação explícita do dono (push, Pages, YouTube). | AGENTS.md |
| 1.7 | **Push agora** | Dono autorizou em 2026-12-02: corrigir o remote e subir docs+pipeline para o GitHub já (repo vazio é ponto de risco). | resposta do dono 2026-12-02 |
| 1.8 | Publicação do vídeo | **Assim que ficar pronto** — sem data fixa ("A ideia é usar esse vídeo assim que ele ficar pronto"). | resposta do dono 2026-12-02 |

## 2. Formato e duração

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 2.1 | Formato | Documentário narrado por capítulos, no formato do vídeo base `https://youtu.be/LkVrYKmE4jU` (Academia do Código, história do Delphi, 48 min): voz clonada, trilha contínua, imagens de arquivo, citação de fontes, provocação no final. | `messages.html` L18135 |
| 2.2 | Duração | **~17:30** (não 8–10 min, não 48 min). Teste em 720p antes do final, conforme pedido do dono em 25/11. | pedido do dono |
| 2.3 | Ritmo | 145 palavras/minuto; pausas marcadas (`[pausa]` 0,6 s, `[corte seco]` sem fade). | `roteiro/ROTEIRO.md` (NOTAS DE PRODUÇÃO) |
| 2.4 | Estrutura | **10 capítulos** `cap01_abertura` … `cap10_provocacao` + capítulo **Excel no Brasil** dentro dos 10 (ver `PADRAO.md`). | AGENTS.md |
| 2.5 | Idioma | PT-BR do começo ao fim. | pedido inicial |
| 2.6 | O dono não aparece | Sem câmera, sem vídeo dele. Narração off. | `messages.html` L19647 ("Só não conte comigo") |
| 2.7 | Personagens | Incluir os criadores/pessoas por trás: **Dan Bricklin, Bob Frankston, Mitch Kapor, Charles Simonyi, Steve Jobs, Bill Gates**, Doug Klunder, Jabe Blumenthal, Philip Florence. O dono sentiu falta disso ("Senti falta de falar um pouco de personagens como Gates e os que fizeram pela planilha"). | `messages.html` L19647 |

## 3. Voz

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 3.1 | **Só XTTS v2 local** no Dell 2014. Nunca ElevenLabs nem TTS alternativo. | Pipeline: `D:\AIDSolucoes\ferramentas\clonagem-voz` — texto com acentos + "..." no fim → blocos ≤190 chars → ffmpeg `highpass 90` + `arnndn` (RNN) + `loudnorm` → `saida/clonado_<data>.mp3/.wav`. Referência: `amostras/ref_dono_rnn.wav` (30 s). Python 3.11 venv, 100% local. | `messages.html` L18895, L21591 |
| 3.2 | Arquivo de blocos | `narracao_blocos.txt` (raiz) = 106 linhas formato `NNN\|texto` = versão atual dos 106 blocos. | gerado em 26/11 |
| 3.3 | Entrega do áudio | `assets/audio/narracao_final.mp3` (+ `narracao_final.srt`) no projeto. | `INSTRUCOES_XTTS.md` |
| 3.4 | **Onde roda o XTTS (2026-12-02)** | **Nesta máquina**, em venv dentro da pasta única. O dono decidiu trocar do Dell 2014 para cá. Nada muda no som: mesmo modelo XTTS v2, mesma referência `ref_dono_rnn.wav`, mesmo pós-ffmpeg. Instalar Python 3.11 + Coqui TTS + torch é aprovado. | resposta do dono 2026-12-02 |
| 3.5 | Referência de voz | `amostras/ref_dono_rnn.wav` + `amostras/rnnoise_model.rnn` estão no Dell 2014 e **precisam ser copiados** para a pasta única antes de gerar áudio. | verificado 2026-12-02 |

## 4. Som e imagem

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 4.1 | Música | **Lo-fi**, podendo mesclar com o estilo do vídeo base. Sem melodia óbvia sob a voz; nunca acima de −22 dB. | `messages.html` L19647 ("Lo-fi, mas pode mesclar") |
| 4.2 | Trilha atual | `assets/musica/bed.wav` é **procedural** (gerada por `scripts/gera_musica.py`, numpy) — original, zero risco de direito autorais, porém dura 62 s e é ambiente/pad, **não lo-fi**. Precisa ser refeita para ~17:30 em estilo lo-fi. | verificado 2026-12-02 |
| 4.3 | Imagens | Reais/de arquivo: prints do VisiCalc, Lotus, Excel 1.0–4.0, Ribbon, Clippy, fotos históricas. Nada de placeholder. Arte gerada só se o dono souber. | AGENTS.md |
| 4.4 | Fotos de pessoas | Só foto **pública** das pessoas citadas. | `messages.html` L19647 (item 4) |
| 4.5 | Criativo | O agente escolhe o que engajar/reter mais ("veja aquilo que for melhor que mais engajar ou reter o público"). O dono só não quer aparecer. | `messages.html` L19647 (item 3) |
| 4.6 | Licenças | Antes de usar imagem/música de terceiro: verificar licença/domínio público/CC e registrar **aqui** a origem. Copiar para a pasta única, nunca linkar. | AGENTS.md |
| 4.7 | Marcas | Nunca usar logo de terceiro de forma que sugira parceria com o canal. | `roteiro/ROTEIRO.md` |

## 5. Roteiro

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 5.1 | Roteiro **base aprovado** | 10 blocos com datas verificadas (BLOCO 1 abertura → BLOCO 10 fechamento), entregue ao dono em 25/11 16:13. Inclui **BLOCO 8 Excel chega ao Brasil** e **BLOCO 9 os nomes da comunidade brasileira**. Texto integral copiado em `docs/ROTEIRO_BASE_APROVADO.md`. | `messages.html` L19527–L19610 |
| 5.2 | Roteiro **estendido** | `roteiro/ROTEIRO.md` — ~2.500 palavras, título "O EXCEL NÃO NASCEU PRA GANHAR", gerado na madrugada de 26/11. Foi corrigido em **2026-12-02** (versão 2): recebeu o **capítulo 6 Excel no Brasil** (texto dos blocos 8/9 aprovados) e a **frase final obrigatória**, e foi renumerado para os 10 capítulos do `PADRAO.md`. **Aguarda conferência do dono** antes de virar narração. | `roteiro/ROTEIRO.md` |
| 5.3 | Provocação final (obrigatória) | "**e agora com IA como vai sobreviver o Excel? Deixe seu comentário**" — gravada pelo dono: "quero colocar uma provocação no final dele com a pergunta *e agora com IA como vai sobreviver o Excel? deixe seu comentário*". | `messages.html` L20087 |
| 5.4 | Capítulo Brasil obrigatório | Savastano, Trovato, Rieper, Jennifer Oliveira, Karine Lago, Leonardo Karpinski foram verificados pelo dono. O roteiro base aprovado usa os 6 nomes abaixo (ver 5.5). | `messages.html` L19031, L19611 |
| 5.5 | Nomes verificados do Brasil | **João Benito Savastano** (MVP desde 2005, 1º do Brasil), **Alessandro Trovato** (~2015, "A Máquina"), **Marcos Rieper** (2021, VBA), **Otto Cannataro**, **Matheus Sousa**, **Max Andrade**, **Jennifer Oliveira** (Power BI/Excel). Karpinski, se citado, **não** como MVP: "MCT + referência Power BI/Excel". | `messages.html` L19611 |
| 5.6 | Short `FE8vcvntYo` | **Não incorporado** até aqui: não faz parte do roteiro aprovado, e mudar roteiro exige aprovação. Se o dono quiser, é uma decisão nova. | decisão da sessão 2026-12-02 |
| 5.7 | Fatos | Toda data/nome/número precisa de fonte na tabela de verificação cruzada antes de ir para a narração. Não confirmado → não afirma. | AGENTS.md |

## 6. Produção e ferramentas

| # | Decisão | Detalhe | Origem |
|---|---|---|---|
| 6.1 | Stack | Windows + Python + ffmpeg + `scripts/monta_documentario.py`. Render 1080p H.264/AAC, legenda queimada, marcadores de capítulo YouTube. | AGENTS.md |
| 6.2 | Onde roda o quê | ver `docs/STATUS.md` (seção "Onde roda cada etapa"). | AGENTS.md |
| 6.3 | Teste 720p | Antes do render final, gerar versão 720p para o dono conferir (pedido em 25/11). | `messages.html` |
| 6.4 | expxdev | Instalado nesta pasta em 2026-12-02 com as 9 skills (prodx, sprintx, runx, legadox, stackx, mergex, memox, buildx, designx) para OpenCode. `expx doctor` só emite avisos de versão sem tag. | sessão 2026-12-02 |
| 6.5 | Lições (não repetir) | 1) Já entreguei vídeo **sem voz, sem música, sem 17:30, com AID e com placeholder** — nunca entregar nada assim de novo. 2) Nunca refazer pergunta já respondida. 3) Sempre validar saída real (arquivo existe? duração? tem áudio?) antes de dizer "pronto". | `messages.html` L21507 |

---

## Pendências que dependem do dono

1. **Conferir o roteiro v2** (`roteiro/ROTEIRO.md`) — capítulo 6 Brasil inserido + frase final — antes de gerar a narração. ✅ pedido em 2026-12-02, resposta pendente.
2. **Copiar do Dell 2014** para a pasta única: `D:\AIDSolucoes\ferramentas\clonagem-voz\amostras\ref_dono_rnn.wav` e `amostras\rnnoise_model.rnn` (sem isso não há voz clonada).
3. Data-alvo de publicação → **resolvido**: publicar assim que ficar pronto (1.8).

## Já decidido, não perguntar de novo

- Push no GitHub: **autorizado** (1.7).
- XTTS nesta máquina: **autorizado** (3.4).
- Duração 17:30, 10 capítulos, lo-fi, zero AID, provocação final: **decididos** (tabela 2, 4, 5).
