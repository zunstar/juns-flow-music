"""Small original 4/4 sketch instrument. Beats are quarter notes, pitches are MIDI."""
import wave
import numpy as np

RATE = 44100


def render(path, bpm, notes, roots, backbeat):
    beat = 60 / bpm
    track = np.zeros((round(RATE * beat * 32), 2))
    rng = np.random.default_rng(41)

    def hit(start, length, pitch, kind, level, pan=0):
        i = round(start * beat * RATE)
        buf = track[i:i + round(length * beat * RATE)]
        t = np.arange(len(buf)) / RATE
        phase = 2 * np.pi * 440 * 2 ** ((pitch - 69)/12) * t
        if kind == 'kick':
            y = np.sin(2*np.pi*(48*t + 2.2*(1-np.exp(-42*t))))*np.exp(-13*t)
        elif kind in ('hat','rim'):
            noise = np.diff(rng.normal(size=len(t)+1))
            y = (noise*.24 + (np.sin(t*5100)*.45 if kind=='rim' else 0))*np.exp(-t*(28 if kind=='rim' else 67))
        elif kind == 'bass':
            y = (np.sin(phase)+.18*np.sin(phase*2))*np.exp(-2*t)
        else:
            y = (np.sin(phase + .75*np.sin(phase*2.01)*np.exp(-11*t))+.16*np.sin(phase*3))*np.exp(-4*t)
        envelope = np.minimum(1,t*320)*np.clip((len(t)/RATE-t)*45,0,1)
        buf += (level*y*envelope)[:,None]*np.array([1-pan,1+pan])

    for bar in range(8):
        base = 4*bar
        root = roots[bar%4]
        for interval in [12,19,26]:
            hit(base,3.8,root+interval,'keys',.09,(interval-19)/15)
        if bar != 3:
            for pos in (0,1.75,2.5):
                hit(base+pos,.6,root,'bass',.25)
            for pos in (0,2.5):
                hit(base+pos,.5,36,'kick',.42)
            for pos in backbeat:
                hit(base+pos,.4,60,'rim',.32)
            for step in range(8):
                hit(base+step*.5+.04*(step%2),.17,80,'hat',.085 if step%2 else .045,.27)
        for offset,pitch in notes:
            if bar%2 and offset>2:
                pitch -= 2
            hit(base+offset,.8,pitch,'keys',.215)
            hit(base+offset+.75,.55,pitch,'keys',.038,-.6)
    track[-2205:] *= np.linspace(1,0,2205)[:,None]
    with wave.open(str(path),'wb') as out:
        out.setparams((2,2,RATE,0,'NONE',''))
        out.writeframes((np.tanh(track)*29000).astype('<i2').tobytes())
