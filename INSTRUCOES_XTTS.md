# Instruções para gerar a narração no Dell 2014 (XTTS v2)

## Pipeline
```
texto com acentos + "..." no fim → blocos 190 chars → ffmpeg highpass 90 + arnndn (RNN) + loudnorm
```

## Referência
`D:\AIDSolucoes\ferramentas\clonagem-voz\amostras\ref_dono_rnn.wav` (30s limpos com RNN)

## Saída
`D:\AIDSolucoes\ferramentas\clonagem-voz\saida\clonado_<data>.mp3/.wav`

## Passos no Dell 2014 (PowerShell)

```powershell
# 1. Ativar venv
cd D:\AIDSolucoes\ferramentas\clonagem-voz
.\venv\Scripts\Activate.ps1

# 2. Copiar o arquivo narracao_blocos.txt para esta pasta (ou usar caminho de rede)

# 3. Gerar áudio por bloco (exemplo Python)
python -c "
import torch
from TTS.api import TTS
tts = TTS('tts_models/multilingual/multi-dataset/xtts_v2', gpu=False)
with open('narracao_blocos.txt', encoding='utf-8') as f:
    linhas = f.readlines()
for i, linha in enumerate(linhas, 1):
    num, texto = linha.split('|', 1)
    texto = texto.strip()
    if not texto: continue
    out = f'saida/bloco_{int(num):03d}.wav'
    tts.tts_to_file(text=texto, file_path=out, speaker_wav='amostras/ref_dono_rnn.wav', language='pt')
    print(f'Bloco {num} OK -> {out}')
"

# 4. Juntar todos os blocos com ffmpeg (crossfade 50ms)
# Criar lista
Get-ChildItem saida\bloco_*.wav | Sort-Object Name | ForEach-Object { "file '$($_.Name)'" } | Set-Content saida\lista.txt

# Concatenar
ffmpeg -f concat -safe 0 -i saida\lista.txt -c copy saida\narracao_bruta.wav

# 5. Pós-processamento (highpass 90 + arnndn RNN + loudnorm)
ffmpeg -i saida\narracao_bruta.wav -af "highpass=f=90,arnndn=m='amostras/rnnoise_model.rnn',loudnorm=I=-16:TP=-1.5:LRA=11" saida\narracao_final.wav

# 6. MP3 final
ffmpeg -i saida\narracao_final.wav -c:a libmp3lame -b:a 192k saida\narracao_final.mp3

# 7. Copiar narracao_final.mp3 para o projeto Linux:
# /home/ubuntu/projetos/dyeixcel-historia/assets/audio/narracao_final.mp3
```

## Arquivos necessários no Dell 2014
- `narracao_blocos.txt` (106 linhas, formato `NNN|texto...`)
- `amostras/ref_dono_rnn.wav`
- `amostras/rnnoise_model.rnn` (modelo RNN do ffmpeg)
- Python 3.11 venv com `coqui-tts`, `torch`

## No Linux (após receber o áudio)
```bash
cd /home/ubuntu/projetos/dyeixcel-historia
# Substituir abertura.mp3 por narracao_final.mp3
# Ajustar monta_preview.py para usar a narração completa
# Rodar: python scripts/monta_preview.py  (vai gerar preview completo)
```