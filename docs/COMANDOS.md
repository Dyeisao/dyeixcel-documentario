# COMANDOS — Excel History

Regra: **só comandos que já existem ou que já foram executados.** Nunca adivinhar um comando.

## Ambiente (verificado 2026-12-02)

```
python --version     -> Python 3.14.5   (C:\Python314\python.exe)
ffmpeg -version      -> ffmpeg 9.0.2-full_build-www.gyan.dev
python -c "import PIL, numpy"  -> PIL 12.3.0 / numpy 2.4.4   (ok)
python -c "import TTS"         -> FALHA (XTTS não está nesta máquina; e Python 3.14)
```

## expxdev (instalado em 2026-12-02)

```
npx -y expxdev init --skills prodx,sprintx,runx,legadox,stackx,mergex,memox,buildx,designx --harness opencode --yes
   -> ✓ instaladas: prodx, sprintx, runx, legadox, stackx, mergex, memox, buildx, designx
npx -y expxdev doctor
   -> só avisos: skills não travadas em tag publicada (segue branch main)
```

## Acesso à VPS Hermes (executado com sucesso em 2026-12-02)

```
# Tailscale (dell2014 = 100.125.22.110 · instance-20261103-0954 = 100.89.32.112)
tailscale status

# NÃO usar o IP público antigo: 164.152.39.218 mudou de host key
ssh -i %USERPROFILE%\.ssh\oracle-hermes ubuntu@100.89.32.112 "ls /home/ubuntu/projetos/dyeixcel-historia"

# Baixar o projeto inteiro (tar sem .venv) para a pasta única
ssh -i %USERPROFILE%\.ssh\oracle-hermes ubuntu@100.89.32.112 "cd /home/ubuntu/projetos/dyeixcel-historia && tar czf /tmp/projeto.tar.gz --exclude=.venv ."
scp -i %USERPROFILE%\.ssh\oracle-hermes ubuntu@100.89.32.112:/tmp/projeto.tar.gz ".\.tmp\projeto.tar.gz"
tar -xzf ".\.tmp\projeto.tar.gz" -C "D:\AIDSoluções\DyeiXcel\Youtube\Historia"
```

- Chave: `C:\Users\Dyeison\.ssh\oracle-hermes` (sem passphrase).
- `~/.ssh/known_hosts` do usuário tem também `dell2014`, que resolve para 100.125.22.110.

## Não funciona hoje

```
ssh dyeison@dell2014     -> Permission denied (publickey,password,keyboard-interactive)
git push                  -> remote é o alias "github-dyeixcel", que não existe nesta máquina (sem ~/.ssh/config)
ssh ubuntu@164.152.39.218 -> host key MUDOU — não usar
```

## Pipeline de voz (roda no Dell 2014 — ver INSTRUCOES_XTTS.md)

Passos reais documentados em `INSTRUCOES_XTTS.md` (venv → XTTS por bloco → concat → ffmpeg highpass/arnndn/loudnorm → mp3 → copiar para `assets/audio/narracao_final.mp3`).

## Render

- `python scripts/monta_preview.py` — preview da abertura (~52 s). **Ainda não rodou nesta máquina** (caminho do ffmpeg está fixo para o Hermes).
- `python scripts/monta_documentario.py` — documentário completo. Pendências: caminho do ffmpeg, capítulo Brasil, `assets/audio/narracao_final.mp3` + `.srt`.
