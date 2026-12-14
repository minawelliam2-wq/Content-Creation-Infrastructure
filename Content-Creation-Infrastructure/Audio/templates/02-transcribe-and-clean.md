# تمبلت: فرّغ الصوت لمكتوب + نضّفه

## إمتى تستخدمه
سجلت صوت أو فيديو، وعايز: (أ) نص مكتوب، (ب) صوت أنضف.

## الجزء الأول: التنضيف (اعمله الأول)

```bash
ffmpeg -y -i input.mp3 -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" cleaned.wav
```

اللي بيحصل في السطر ده:
- `highpass=f=80` — بيشيل الهدير الواطي (هوا المكيف، دبدبة الترابيزة).
- `afftdn=nf=-25` — بيشيل الوشوشة الثابتة.
- `loudnorm` — بيوحّد مستوى الصوت على مقاس النشر.

## الجزء الثاني: التفريغ

**١) نزّل faster-whisper:**

```bash
pip install faster-whisper
```

**٢) احفظ الملف ده باسم `to_srt.py` جنب الصوت:**

```python
import sys
from faster_whisper import WhisperModel

def stamp(seconds):
    h = int(seconds // 3600)
    m = int(seconds % 3600 // 60)
    s = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

audio = sys.argv[1]
out = sys.argv[2]

model = WhisperModel("medium", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="ar", vad_filter=True)

with open(out, "w", encoding="utf-8") as f:
    for i, seg in enumerate(segments, 1):
        f.write(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{seg.text.strip()}\n\n")

print("خلص:", out)
```

**٣) شغّله:**

```bash
python to_srt.py cleaned.wav subs.srt
```

## اللي بيطلع
ملف `subs.srt` — نص عربي بتوقيت. ده اللي هتحرقه على الفيديو في `Video_Automation/templates/01-short-with-arabic-subtitles.md`.

## لو التفريغ بطيء
غيّر `"medium"` لـ `"small"` في السكريبت. أسرع، ودقته أقل شوية.
لو عندك كارت شاشة NVIDIA، غيّر `device="cpu", compute_type="int8"` لـ `device="cuda", compute_type="float16"`.
