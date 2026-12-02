# STATUS — Excel History

Última atualização: **2026-12-02**. Leia isto + `AGENTS.md` + `docs/DECISOES.md` **antes** de qualquer ação.

## Onde roda cada etapa

| Etapa | Onde roda | Estado |
|---|---|---|
| Pesquisa, roteiro, docs, git | **máquina local** (Windows, esta pasta) | ✅ funcionando |
| Render/ffmpeg (Linux) | **VPS Hermes** `ubuntu@100.89.32.112` (Tailscale), `/home/ubuntu/projetos/dyeixcel-historia` | ✅ acessível com `~/.ssh/oracle-hermes` |
| Render/ffmpeg (Windows) | **máquina local**, ffmpeg 9.0.2 `C:\...ffmpeg.exe` | ✅ disponível; `scripts/monta_documentario.py` ainda aponta para ffmpeg do Hermes — precisa de ajuste de caminho |
| Narração (XTTS v2) | **Dell 2014** `D:\AIDSolucoes\ferramentas\clonagem-voz` | ⚠️ máquina **online** no Tailscale (`100.125.22.110`, portas 22/445/3389 abertas), mas a chave SSH local **não autentica** (`dyeison@dell2014: Permission denied`) — falta credencial/autorização |
| Assets gráficos | local (Python 3.14 + PIL 12.3 + numpy 2.4) | ✅ `scripts/gera_assets.py` roda |
| GitHub Pages | `Dyeisao/dyeixcel-documentario` | ❌ repo **vazio** (push nunca saiu) |

### Atenção — máquina VPS
- O IP público antigo `164.152.39.218` **mudou de host key**: não usar, não aceitar host key nova desse IP.
- A VPS atual do Hermes é `100.89.32.112` (Tailscale, nome `instance-20261103-0954`), usuário `ubuntu`.
- Localmente o git remote está gravado como alias `github-dyeixcel:Dyeisao/dyeixcel-documentario.git` — esse alias **não existe** nesta máquina (sem `~/.ssh/config`), ou seja, `git push` daqui falha.

## O que já existe (recuperado da VPS em 2026-12-02)

| Item | Caminho | Estado |
|---|---|---|
| Roteiro estendido (~2.100 palavras, 11 seções) | `roteiro/ROTEIRO.md` | ✅ — **sem capítulo Brasil**, **sem aprovação do dono** |
| Roteiro base aprovado (10 blocos, com Brasil) | `docs/ROTEIRO_BASE_APROVADO.md` | ✅ copiado do histórico |
| Blocos de narração | `narracao_blocos.txt` (raiz, 106 linhas, 2.089 palavras ≈ 14:20) e `roteiro/narracao_blocos.txt` (79 linhas) | ⚠️ divergentes; usar o da raiz quando o roteiro for fechado |
| Narração limpa (sem cues visuais) | `narracao_texto_limpo.txt` | ✅ 106 linhas |
| Instruções do pipeline de voz | `INSTRUCOES_XTTS.md` | ✅ |
| Script de montagem | `scripts/monta_documentario.py` | ⚠️ precisa: caminho do ffmpeg Windows, capítulo Brasil, tempos derivados da narração |
| Preview | `scripts/monta_preview.py` | ✅ (abertura ~52 s) |
| Gerador de assets | `scripts/gera_assets.py` | ✅ (gera quadro, título, lower thirds) |
| Gerador de trilha | `scripts/gera_musica.py` | ⚠️ 62 s ambiente, não lo-fi, não cobre 17:30 |
| Trilha | `assets/musica/bed.wav` (10,9 MB / 62 s) | ⚠️ refazer (ver DECISOES 4.2) |
| Fontes (Barlow, Bebas Neue) | `assets/fontes/*.ttf` | ✅ |
| Pesquisa (Wikipedia/refs) | `pesquisa/*.json|*.txt` | ✅ 15 tópicos (Excel, VisiCalc, Lotus, Multiplan, Clippy, Simonyi, Kapor, Frankston…) |
| Render de teste | `render/s0.mp4` (327 KB) + `render/legendas.ass` | ✅ só preview da abertura |
| Deploy GitHub | `.github/workflows/deploy.yml` + `DEPLOY.md` | ✅ mas push nunca aconteceu |

## Imagens por capítulo (estado real)

| Pasta | Arquivos | Avaliação |
|---|---|---|
| `cap01_abertura` | quadro, quadro_apagado, quadro_apagado_v | ✅ recriação de quadro-negro (arte própria, aceitável) |
| `cap02_visicalc` | apple2.jpg, bricklin.jpg, cena_visicalc.png, visicalc.png | ⚠️ visicalc.png tem só 2,9 KB (provável placeholder/erro) |
| `cap03_lotus` | ibmpc.jpg, kapor.jpg, lotus123.png | ⚠️ lotus123.png 6 KB (tela 2,9"?) |
| `cap04_excel_mac` | simonyi.jpg, cena_excel.png | ❌ `cena_excel.png` = 15.107 bytes (placeholder) |
| `cap05_windows` | cena_apple2.png | ❌ placeholder (imagem da abertura reaproveitada) |
| `cap06_clippy` | clippy.png | ⚠️ 53 KB, precisa tela real do Office 97 |
| `cap07_maturidade` | titulo.png | ❌ só título, sem foto real |
| `cap08_ribbon` | cena_excel.png | ❌ placeholder |
| `cap09_python` | cena_excel.png | ❌ placeholder |
| `cap10_provocacao` | quadro_apagado.png | ✅ recriação |

Faltam: tela real do Excel 1.0 (Mac), Excel 2.05/3.0 Windows, Ribbon 2007, Power Query/LAMBDA, Jobs & Gates no Tavern on the Green, Lotus 1-2-3 em DOS (tela grande), clipes de mídia da época.

## Pendências (em ordem de execução)

1. **Docs** — ✅ DECISOES/STATUS/PADRAO/ROTEIRO/COMANDOS criados nesta sessão.
2. **Inserir o capítulo Brasil** no roteiro estendido + alinhar `narracao_blocos.txt` → **aguarda aprovação do dono**.
3. **Aprovação do roteiro** (roteiro vigente com Brasil) — bloqueia narração e render.
4. **Voz**: resolver acesso ao Dell 2014 (chave/credencial) ou caminho alternativo aprovado.
5. **Imagens reais** dos 10 capítulos (baixar de fontes de domínio público/CC e registrar origem em DECISOES).
6. **Trilha lo-fi** de 17:30 (refazer `gera_musica.py` ou biblioteca livre, registrado).
7. **SRT sincronizado** com a narração final (legendas).
8. **Teste 720p** → conferência do dono → **render 1080p**.
9. **Push** para `Dyeisao/dyeixcel-documentario` (só com autorização).
10. **Publicação** (só com autorização) — data-alvo: **não definida**.
