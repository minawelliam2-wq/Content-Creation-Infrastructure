# يحوّل أي صوت أو فيديو لملف ترجمة .srt بالعربي
# الاستخدام: python to_srt.py video.mp4 subs.srt
# محتاج: pip install faster-whisper

import sys
from faster_whisper import WhisperModel


def stamp(seconds):
    h = int(seconds // 3600)
    m = int(seconds % 3600 // 60)
    s = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


if len(sys.argv) < 3:
    print("الاستخدام: python to_srt.py <الصوت أو الفيديو> <ملف الناتج.srt>")
    sys.exit(1)

audio = sys.argv[1]
out = sys.argv[2]

# "small" أسرع، "medium" أدق، "large-v3" الأدق وبيحتاج جهاز قوي
model = WhisperModel("medium", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="ar", vad_filter=True)

with open(out, "w", encoding="utf-8") as f:
    for i, seg in enumerate(segments, 1):
        f.write(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{seg.text.strip()}\n\n")

print("خلص:", out)
