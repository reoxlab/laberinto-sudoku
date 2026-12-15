"""Composición original para este vídeo, dedicada al dominio público bajo CC0 1.0."""
import wave
import numpy as np


def sintetizar():
    """Sin parámetros, escribe un WAV estéreo de 45 s a 48 kHz. Devuelve el pico relativo."""
    fs = 48000
    mezcla = np.zeros((45*fs, 2))
    rng = np.random.default_rng(12229)

    def nota(t, dur, midi, amp, pan, tipo):
        """Suma un timbre al búfer. Tiempo y duración en s, altura MIDI, amplitud lineal,
        panorama de 0 a 1 y tipo instrumental. No devuelve valor y corta al final del tema.
        """
        i = round(t*fs)
        dst = mezcla[i:i+round(fs*dur)]
        x = np.arange(len(dst))/fs
        fase = 2*np.pi*440*2**((midi-69)/12)*x
        onda = np.sin(fase)+.24*np.sin(2.002*fase)+.1*np.sin(3*fase)
        ataque = .007
        if tipo == 'aire':
            onda = rng.standard_normal(len(x))
            onda = np.diff(onda, prepend=0)
        if tipo == 'bombo':
            onda = np.sin(300*x+24*(1-np.exp(-48*x)))
        if tipo == 'fondo':
            ataque = .28
            onda += .55*np.sin(.996*fase)
        env = (1-np.exp(-x/ataque))*np.exp(-4*x/dur)*np.minimum(1,(dur-x)*30)
        dst += (amp*onda*env)[:, None]*np.sqrt([1-pan, pan])

    acordes = [(38,57,60,65,76),(34,53,57,62,72),(41,57,60,67,72),(36,55,59,64,74)]
    for j in range(15):
        bajo, *a = acordes[j%4 if j<14 else 0]
        for k, n in enumerate(a):
            nota(3*j, 5, n, .19, .2+.2*k, 'fondo')
        for k, grado in enumerate([0,1,2,3,2,1,0,2,1,3,2,0]):
            t = 3*j+.25*k
            if j == 14 and k > 2:
                break
            if k%3 == 0 or j%3 != 0:
                nota(t, .88, a[grado]+(12 if grado<2 else 0), .14, .3+.4*(k%2), 'pulso')
            if k in (0,6,9):
                nota(t, 1.45, bajo+(7 if k==9 else 0), .34, .5, 'bajo')
            if k%3 == 0:
                nota(t,.42,0,.32,.5,'bombo')
            if k%3 == 2:
                nota(t,.11,0,.047,.62,'aire')
    mezcla[-96000:] *= np.linspace(1,0,96000)[:,None]
    mezcla *= .1/np.sqrt(np.mean(mezcla**2))
    pico = abs(mezcla).max()
    assert pico < .98
    with wave.open('/tmp/laberinto.wav','wb') as wav:
        wav.setparams((2,2,fs,0,'NONE','NONE'))
        wav.writeframes((mezcla*32767).astype('<i2').tobytes())
    return pico


if __name__ == '__main__':
    print(sintetizar())
