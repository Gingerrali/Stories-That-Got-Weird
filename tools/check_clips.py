"""Задължителната проверка на всеки клип: ffmpeg прави контактен лист, Whisper записва какво казват героите.

Един или няколко клипа:  python tools/check_clips.py videos/X/clips/clip16.mp4 ... --doc videos/X/X-Production.md
Пълният клип:            python tools/check_clips.py videos/X/X-FULL.mp4 --full --clips 11-15 --doc videos/X/X-Production.md

Листовете отиват в --out (по подразбиране временна папка извън репото). Нищо във видеата не се променя.
Инсталиране: how-we-work/04-tools-and-programs.md
"""
import argparse, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

SR = 16000
MODEL = "mlx-community/whisper-small.en-mlx"
ONES = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                    "fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}


def ffmpeg_exe():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return shutil.which("ffmpeg") or sys.exit("Няма ffmpeg, виж how-we-work/04-tools-and-programs.md")


def audio(ff, path):
    raw = subprocess.run([ff, "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def transcriber():
    try:
        import mlx_whisper
        return lambda a: mlx_whisper.transcribe(a, path_or_hf_repo=MODEL, language="en", condition_on_previous_text=False)["text"]
    except ImportError:
        try:
            import whisper
        except ImportError:
            return None
        m = whisper.load_model("small.en")
        return lambda a: m.transcribe(a, language="en", condition_on_previous_text=False)["text"]


def script_lines(doc):
    """Репликите от документа: {номер на клип: [реплики]}."""
    out = {}
    for part in re.split(r"(?m)^### ", Path(doc).read_text(encoding="utf-8"))[1:]:
        m = re.match(r"CLIP (\d+)\b.*VIDEO PROMPT", part)
        i = part.find("EXACT SPOKEN DIALOGUE")
        if m and i >= 0:
            out[int(m[1])] = re.findall(r'[“"]([^”"]+)[”"]', part[i:part.find("FINAL FRAME", i)])
    return out


def words(s):
    """Думите без пунктуация; числата винаги с цифри, защото Whisper пише „400“ и „40%“ вместо „four hundred“ и „forty percent“."""
    s = re.sub(r"(\d),(?=\d{3})", r"\1", s.replace("’", "'")).replace("World War III", "World War 3")
    s = re.sub(r"\$(\d+)( million| billion)?", r"\1\2 dollars", s).replace("%", " percent")
    res, num = [], None  # num: числото, което се събира в момента
    for w in re.findall(r"[a-z0-9']+", s.lower()):
        if w in TENS and (num is None or (num and num % 100 == 0)):  # „four hundred ninety-nine“ = 499
            num = (num or 0) + TENS[w]
        elif w in ONES and (num is None or (num >= 20 and num % 10 == 0 and 0 < ONES[w] < 10)):
            num = (num or 0) + ONES[w]
        elif w in ("hundred", "thousand") and (num is not None or (res and res[-1].isdigit())):
            num = (num if num is not None else int(res.pop())) * (100 if w == "hundred" else 1000)
        else:
            if num is not None:
                res.append(str(num))
            num = TENS.get(w, ONES.get(w))
            if num is None:
                res.append(w)
    return res + ([str(num)] if num is not None else [])


ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="+", type=Path)
ap.add_argument("--full", action="store_true", help="файлът е пълният клип, реже се на клипове по 10 сек")
ap.add_argument("--clips", help="само тези клипове от пълния, например 11-15")
ap.add_argument("--doc", help="документът с промптовете (.md), за сравнение на репликите")
ap.add_argument("--out", type=Path)
a = ap.parse_args()
out = a.out or Path(tempfile.mkdtemp(prefix="check-clips-"))
out.mkdir(parents=True, exist_ok=True)
ff, hear, want = ffmpeg_exe(), transcriber(), script_lines(a.doc) if a.doc else {}

jobs = []  # (номер, файл, начало, дължина, звук)
for f in a.files:
    snd = audio(ff, f)
    if a.full:
        n = round(len(snd) / SR / 10)
        step = len(snd) / SR / n
        lo, hi = map(int, a.clips.split("-")) if a.clips else (1, n)
        jobs += [(k, f, (k - 1) * step, step, snd[int((k - 1) * step * SR):int(k * step * SR)]) for k in range(lo, hi + 1)]
    else:
        m = re.search(r"(\d+)$", f.stem)
        jobs.append((int(m[1]) if m else 0, f, 0, len(snd) / SR, snd))



def sheet(job):
    k, f, start, dur, _ = job
    subprocess.run([ff, "-v", "error", "-y", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", str(f), "-frames:v", "1",
                    "-vf", "fps=1,scale=384:-1,tile=5x2", str(out / f"{f.stem}-clip{k}.jpg")], check=True)


pool = ThreadPoolExecutor(2)  # листовете се правят, докато Whisper слуша
sheets = [pool.submit(sheet, j) for j in jobs]
bad = 0
for k, f, start, dur, snd in jobs:
    if not hear:
        continue
    said = hear(snd).strip()
    line = f"Клип {k} ({dur:.1f} сек): чува се: {said}"
    if k in want:
        ok = words(said) == words(" ".join(want[k]))
        bad += not ok
        line += "\n   дословно" if ok else f"\n   РАЗЛИКА, в сценария: {' | '.join(want[k])}"
    print(line, flush=True)
for s in sheets:
    s.result()
print(f"\nЛистове: {out}" + (f"\nЗа преглед: {bad} от {len(jobs)}" if want and hear else ""))
if not hear:
    sys.exit("Няма Whisper: репликите НЕ са проверени. Виж how-we-work/04-tools-and-programs.md")
