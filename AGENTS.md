# excel-history — Regras do Projeto

Em CADA futura sessão sobre este projeto, leia este AGENTS.md e `docs/STATUS.md` primeiro e siga-os estritamente.

Regras globais (`~/.config/opencode/AGENTS.md`) e da área (`D:\AIDSoluções\AREA.md`) também valem. Em conflito, este arquivo prevalece.

## REGRAS PERMANENTES

### 1. Identidade
- Nome do projeto: **Excel History** (documentário do canal **DyeiXcel**). Use este nome em todo arquivo, pasta, branch, commit e doc.
- **OBJECTIVO:** produzir um documentário narrado de **~17:30** sobre a história do Excel — da folha de 1907 (Mattessich) passando por VisiCalc, Multiplan, Lotus 1-2-3, Excel 1.0–5.0, VBA, Power Query, Python in Excel e Copilot, incluindo o capítulo **Excel no Brasil** — no formato do vídeo base que inspirou o projeto: https://youtu.be/LkVrYKmE4jU (documentário narrado com voz clonada, trilha, imagens de arquivo, capítulos e provocação final). Público: canal DyeiXcel (dicas/planilhas em PT-BR).
- **Pasta única:** `D:\AIDSoluções\DyeiXcel\Youtube\Historia\`
- **Repositório:** https://github.com/Dyeisao/dyeixcel-documentario (único remoto do projeto, `origin`; slug `dyeixcel-documentario`). Atenção: o repo está **vazio** — o push inicial falhou por deploy key e nunca foi concluído. GitHub Pages publica a pasta `render/` em `https://dyeisao.github.io/dyeixcel-documentario/` quando o push existir.
- Tipo: projeto de **conteúdo/vídeo** (pesquisa → roteiro → narração → montagem → publicação), não projeto de software.

### 2. Padrão (nunca desviar)
- Na primeira sessão, montar `docs/PADRAO.md` UMA vez a partir do vídeo base e do roteiro aprovado: estrutura de 10 capítulos (`cap01_abertura` … `cap10_provocacao`), ritmo, duração por capítulo, estilo de imagem/trilha e a provocação final. Depois, consultar só esse arquivo; não refazer a análise do vídeo base.
- Se algo não estiver coberto pelo padrão, perguntar antes de inventar.
- Nunca invente estrutura, pasta, nome de arquivo ou capítulo fora do padrão registrado.

### 3. Pasta única
- Tudo (roteiro, fontes, assets, scripts, áudio, render, docs, logs, outputs) fica DENTRO da pasta única. Qualquer clone ou espelho de outro repositório também vive dentro, em `espelhos/` (em `.gitignore`).
- Proibido criar, mudar ou instalar algo fora da pasta sem autorização explícita do dono. Se precisar, pare e diga: o quê, onde exatamente e por quê.
- Onde cada etapa roda hoje (VPS Hermes `/home/ubuntu/projetos/dyeixcel-historia/`, Dell 2014 para o XTTS, máquina local) deve ser confirmado em `docs/STATUS.md` antes de executar qualquer etapa.

### 4. Reuso e fontes (ordem de decisão)
Siga esta ordem; pare na primeira opção que cobrir o objetivo. Se cobrir só parte, reutilize essa parte e complete com a próxima.
1. `messages.html` nesta pasta: é o **histórico completo** da conversa do dono com o agente — decisões, roteiro aprovado, correções e lições do projeto. Consulte com `grep` (nunca leia o arquivo inteiro) antes de perguntar qualquer coisa que já tenha sido decidido.
2. O pipeline existente (`scripts/monta_documentario.py`, `assets/`, `narracao_blocos.txt`, `INSTRUCOES_XTTS.md`, `.github/workflows/deploy.yml`) — já construído; adaptar, não reconstruir do zero.
3. Vídeo base (seção 1) para estilo e `docs/PADRAO.md` para estrutura.
4. Fontes primárias para os fatos: Microsoft Learn, Byte, Computing History, entrevistas, artigos originais — toda data/nome entra na tabela de verificação cruzada de `docs/` antes de ir para o roteiro.
- Antes de usar imagem, música ou material de terceiro: verificar licença/domínio público e registrar o resultado em `docs/DECISOES.md`.
- Qualquer coisa reutilizada é copiada PARA este projeto (nunca linkada), adaptada e documentada, com origem registrada.

### 5. Regras de conteúdo e produção
- **Roteiro aprovado é a fonte da verdade.** Mudança de texto, estrutura, capítulos ou duração exige aprovação explícita do dono antes de gerar narração ou vídeo.
- **Voz: só o pipeline local XTTS v2 do dono** (Dell 2014, `D:\AIDSolucoes\ferramentas\clonagem-voz`, referência `amostras/ref_dono_rnn.wav`, blocos de texto ≤190 chars, pós-ffmpeg `highpass 90` + `arnndn` + `loudnorm`). Nunca ElevenLabs, TTS ou voz sintética alternativa sem aprovação — isso já foi decidido e não deve ser perguntado de novo.
- **Conteúdo é do canal DyeiXcel.** Nada de marca AID, links ou produtos AID dentro do vídeo sem aprovação explícita (erro já cometido e corrigido pelo dono).
- **Música e imagens:** somente bibliotecas royalty-free/domínio público/Creative Commons, com origem registrada em `docs/DECISOES.md`. Imagens precisam ser reais/de arquivo (prints do VisiCalc, Lotus, Excel antigo, Clippy, fotos históricas) — nunca placeholder nem arte gerada sem o dono saber.
- **Verificação de fatos:** toda data, nome e número citado precisa estar na tabela de verificação cruzada com fonte. Não confirmado → não afirma no roteiro.
- **Estrutura fixa:** 10 capítulos (`cap01_abertura` … `cap10_provocacao`), trilha de fundo, narração contínua, fechamento com CTA e a provocação final ("e agora com IA como vai sobreviver o Excel? Deixe seu comentário").
- Publicar (push, GitHub Pages ou YouTube) só depois de aprovação explícita do dono.
- **Nunca pergunte de novo o que já foi decidido** — grep em `messages.html` e leia `docs/STATUS.md`/`docs/DECISOES.md` primeiro.

### 6. Plataforma, stack e comandos
- Plataforma: **Windows**. Stack registrada: Python 3.11, XTTS v2 (Coqui TTS), ffmpeg, script `scripts/monta_documentario.py`, GitHub Actions (Pages). Não trocar de stack depois sem aprovação.
- Onde roda cada etapa (Dell 2014, VPS Hermes, máquina local) fica registrado em `docs/STATUS.md`; confirme antes de executar.
- Comandos: `docs/COMANDOS.md` (preenchido pela IA só com comandos que já existem/foram executados). Nunca adivinhe um comando.

### 7. Comportamento em toda sessão
- Ao lidar com este projeto, reconheça-o imediatamente como **Excel History** e aplique estas regras sem exceção.
- Antes de alterar, leia `docs/STATUS.md` e `docs/DECISOES.md`. Antes de perguntar algo ao dono, verifique se a resposta já está em `messages.html`, `docs/` ou neste arquivo.

### Princípio geral
Nunca saia do padrão. Nunca crie nada fora da pasta única. Sempre documente. Sempre prefira scripts/ferramentas sobre o LLM para execução (render, transcrição, processamento de mídia).

## PRIMEIRA EXECUÇÃO
1. Criar a pasta única e este AGENTS.md.
2. Extrair de `messages.html` (via `grep`, nunca lendo tudo) para `docs/DECISOES.md` e `docs/STATUS.md`: roteiro aprovado e versão vigente, decisões (voz XTTS, 17:30, provocação final, canal DyeiXcel sem AID), estado do pipeline (blocos XTTS gerados, assets por capítulo, push pendente) e pendências.
3. Gerar `docs/PADRAO.md` a partir do vídeo base + roteiro aprovado (10 capítulos, ritmo, estilo). Registrar o roteiro aprovado em `docs/ROTEIRO.md`.
4. Entrevistar (em UMA mensagem): onde o pipeline roda hoje (VPS/local/ambos), estado real da narração e dos assets, biblioteca de música escolhida, duração final alvo, se o push para o GitHub/Pages deve ser corrigido agora, data-alvo de publicação.
5. Só então propor o plano e aguardar aprovação.
6. Criar `docs/COMANDOS.md`, `docs/DECISOES.md`, `docs/STATUS.md`.
