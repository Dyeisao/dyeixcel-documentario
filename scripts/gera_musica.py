"""Trilha ambiente original (livre de direitos) para o preview do documental."""
import numpy as np
import wave

SR = 44100
DUR = 62.0
N = int(SR * DUR)
t = np.arange(N) / SR


def note(f, start, dur, amp=0.2, attack=2.2, release=2.6):
    i0, i1 = int(start * SR), int((start + dur) * SR)
    n = i1 - i0
    tt = np.arange(n) / SR
    sig = np.zeros(n)
    for k, (mult, a) in enumerate([(1, 1.0), (2, 0.22), (3, 0.07), (0.5, 0.15)]):
        sig += a * np.sin(2 * np.pi * f * mult * tt + k * 0.4)
    env = np.ones(n)
    a_n = int(attack * SR)
    r_n = int(release * SR)
    env[:a_n] = np.linspace(0, 1, a_n) ** 1.5
    env[-r_n:] *= np.linspace(1, 0, r_n) ** 1.2
    out = np.zeros(N)
    out[i0:i1] = sig * env * amp
    return out


# Am - F - C - G  (frequências em Hz)
chords = [
    [110.00, 164.81, 220.00, 261.63],   # A2 E3 A3 C4
    [87.31, 174.61, 220.00, 261.63],    # F2 F3 A3 C4
    [130.81, 196.00, 261.63, 329.63],   # C3 G3 C4 E4
    [98.00, 146.83, 196.00, 246.94],    # G2 D3 G3 B3
]

pad = np.zeros(N)
seg = 7.5
for rep in range(2):
    for ci, ch in enumerate(chords):
        st = rep * 4 * seg + ci * seg
        for j, f in enumerate(ch):
            pad += note(f, st, seg + 2.0, amp=0.10 if j == 0 else 0.055,
                        attack=2.6, release=3.2)

# sopro de ruído filtrado (ar)
noise = np.random.normal(0, 1, N)
kern = np.hanning(400)
noise = np.convolve(noise, kern / kern.sum(), mode="same") * 0.05
# envelope lento no ruído
noise *= 0.5 + 0.5 * np.sin(2 * np.pi * t / 23.0)

# pulso grave discreto a cada 4s (tensão)
pulse = np.zeros(N)
for k in range(0, int(DUR), 4):
    i0 = int(k * SR)
    n = int(1.6 * SR)
    if i0 + n > N:
        break
    tt = np.arange(n) / SR
    env = np.exp(-tt * 3.2)
    pulse[i0:i0 + n] += np.sin(2 * np.pi * 55 * tt) * env * 0.10

mix = pad + noise + pulse

# reverb simples: delays em paralelo
def comb(sig, delay_s, gain):
    d = int(delay_s * SR)
    out = sig.copy()
    for k in range(1, 6):
        sh = np.zeros_like(sig)
        sh[k * d:] = sig[:-k * d] * (gain ** k)
        out += sh
    return out

wet = (comb(mix, 0.093, 0.42) + comb(mix, 0.137, 0.36)) / 2
mix = 0.55 * mix + 0.45 * wet

# filtro passa-baixa (média móvel longa) para suavizar
kern = np.hanning(90)
mix = np.convolve(mix, kern / kern.sum(), mode="same")

# fade in/out
fi, fo = int(2.0 * SR), int(5.0 * SR)
mix[:fi] *= np.linspace(0, 1, fi)
mix[-fo:] *= np.linspace(1, 0, fo)

# normaliza para -23 dBFS RMS aprox
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.55

# stereo leve
left = mix * 1.0
right = np.roll(mix, int(0.011 * SR)) * 0.98
st = np.stack([left, right], axis=1)
pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")

with wave.open("assets/musica/bed.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("ok", pcm.shape)
