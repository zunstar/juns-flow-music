"""JUNS Flow Music local production workspace."""
import hands  # Checks the OS before loading production dependencies.
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from uuid import uuid4

import imageio_ffmpeg
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field
import groove

BASE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("JUNS_FLOW_MUSIC_PROJECTS", BASE/"projects"))
mcp = FastMCP("JUNS Flow Music", instructions="Read studio_guide('producer') first. Treat references as creative inputs. Never claim to hear an unplayed take.")
hands.attach(mcp)


def folder(name):
    if not re.fullmatch('[A-Za-z0-9_-]{1,64}',name):
        raise ValueError("Use a short ASCII slug")
    path = ROOT/name
    if ROOT.is_symlink() or path.is_symlink():
        raise ValueError("Use local folders")
    return path


def save(name, kind, data):
    dest = folder(name)/f"{kind}-{uuid4().hex[:10]}.json"
    with dest.open('x',encoding='utf-8') as out:
        json.dump(data,out,ensure_ascii=False,indent=2)
    return str(dest)


@mcp.tool()
def studio_guide(stage: str = 'producer') -> str:
    """Read producer, dig, writing, arrange, flow, listen or visual instructions."""
    if stage not in ['producer','dig','writing','arrange','flow','listen','visual']:
        raise ValueError("Unknown stage")
    return (BASE/'skills'/('juns-flow-music-'+stage)/'SKILL.md').read_text(encoding='utf-8')


@mcp.tool()
def start_song(name: str, scene: str, twist: str, listener: str) -> str:
    """Start a track from a physical scene, emotional reversal and listening situation."""
    folder(name).mkdir(parents=True,exist_ok=False)
    return save(name,'brief',dict(scene=scene,twist=twist,listener=listener))


@mcp.tool()
def add_reference(name: str, source: str, moment: str, observation: str, transformation: str) -> str:
    """Record a listening observation, source URL or field note and original transformation."""
    return save(name,'reference',dict(source=source,moment=moment,observation=observation,transformation=transformation))


class Part(BaseModel):
    label: str
    bars: int = Field(ge=1,le=128)
    change: str


@mcp.tool()
def plan_take(name: str, bpm: int, hook: str, palette: str, parts: list[Part],
              variable: str, a: str, b: str, lyrics: str = '') -> dict:
    """Build two 4/4 production prompts, changing only the supplied variable."""
    if not parts or not 40 <= bpm <= 240 or a.strip()==b.strip():
        raise ValueError('Need sections, 40–240 BPM and two distinct treatments')
    bar = 1
    score = []
    for p in parts:
        score.append(f"{(bar-1)*240/bpm:.2f}s bars {bar}-{bar+p.bars-1} {p.label}: {p.change}")
        bar += p.bars
    brief = next(folder(name).glob('brief-*.json'))
    if brief.is_symlink():
        raise ValueError("Invalid brief")
    story = json.loads(brief.read_text(encoding='utf-8'))
    common = '\n'.join([story['scene'],story['twist'],story['listener'],f'4/4, {bpm} BPM. Hook: {hook}',palette,*score,lyrics or 'Instrumental. No vocals.'])
    result = {key:f"{common}\n{variable}: {value}" for key,value in [('A',a),('B',b)]}
    result['seconds'] = round((bar-1)*240/bpm,2)
    result['file'] = save(name,'plan',result)
    return result


@mcp.tool()
def sketch(name: str, bpm: int, notes: list[tuple[float,int]], roots: list[int]) -> list[str]:
    """Render two eight-bar WAV sketches. Supply [beat offset 0–3.99, MIDI pitch] pairs and four bass pitches."""
    if not (40<=bpm<=240 and 1<=len(notes)<=24 and len(roots)==4 and
            all(0<=t<4 and 36<=p<=96 for t,p in notes) and all(25<=r<=55 for r in roots)):
        raise ValueError("Check tempo, offsets and MIDI ranges")
    key = uuid4().hex[:8]
    paths = []
    for label,beats in [('A',[1,3]),('B',[2])]:
        path = folder(name)/f'{key}-{label}.wav'
        groove.render(path,bpm,notes,roots,beats)
        paths.append(str(path))
    save(name,'sketch',dict(bpm=bpm,notes=notes,roots=roots,files=paths))
    return paths


@mcp.tool()
def audition(name: str, download: str, start: float = 0) -> str:
    """Create a local loudness-adjusted 20s WAV excerpt from a selected Downloads audio file."""
    src = Path.home()/'Downloads'/download
    if src.name!=download or src.suffix.lower() not in ['.wav','.mp3','.m4a','.flac','.ogg'] or src.is_symlink() or not src.is_file() or not 0<=start<86400:
        raise ValueError('Choose a completed audio download and offset in seconds')
    out = folder(name)/('listen-'+uuid4().hex[:10]+'.wav')
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-v','error','-n','-protocol_whitelist','file','-ss',str(start),'-i',str(src),'-t','20','-vn','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','44100','-ac','2',str(out)],check=True,timeout=90)
    return str(out)


@mcp.tool()
def log_take(name: str, take: str, moment: str, keep: str, change: str) -> str:
    """Record listening notes or generation state with one next edit."""
    return save(name,'take',dict(take=take,moment=moment,keep=keep,change=change))


@mcp.tool()
def song_status(name: str) -> dict:
    """Resume a song from the project folder and its saved session notes."""
    files = sorted(folder(name).iterdir(),key=lambda p:p.stat().st_mtime)
    return dict(folder=str(folder(name)),files=[p.name for p in files],
                recent=[json.loads(p.read_text(encoding='utf-8')) for p in files if p.suffix=='.json' and not p.is_symlink() and p.stat().st_size<50000][-6:])


if __name__=='__main__':
    mode = sys.argv[1] if len(sys.argv)>1 else 'mcp'
    if mode=='doctor':
        print(ROOT, '@zunstar/browser', BASE/'studio.html')
    elif mode=='demo':
        name='last-bus-'+uuid4().hex[:6]
        start_song(name,'막차 문이 닫혔다','뛰던 사람이 웃는다','밤길, 이어폰')
        print(sketch(name,100,[[0,69],[.75,72],[1.5,76],[2.75,74],[3.5,72]],[38,34,41,36]))
    else:
        mcp.run(transport='stdio')
