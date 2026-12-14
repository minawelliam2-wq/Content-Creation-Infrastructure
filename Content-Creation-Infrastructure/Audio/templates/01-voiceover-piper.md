# تمبلت: تعليق صوتي عربي من سكريبت

## إمتى تستخدمه
عندك سكريبت جاهز وعايز صوت يقراه، من غير ما تسجل بصوتك.

## محتاج إيه
Python + إنترنت مرة واحدة بس (لتنزيل الصوت).

## الخطوات

**١) نزّل Piper:**

```bash
pip install piper-tts
```

**٢) نزّل الصوت العربي (مرة واحدة بس، حجمه حوالي ٦٠ ميجا):**

```bash
python3 -m piper_tts.download_voices ar_JO-kareem-medium
```

**٣) حط السكريبت في ملف اسمه `script.txt`** — سطر واحد لكل جملة، بترميز UTF-8.

**٤) حوّله لصوت:**

```bash
python3 -m piper_tts -m ar_JO-kareem-medium --input-file script.txt -f voice.wav
```

**٥) ظبّط مستوى الصوت وحوّله mp3:**

```bash
ffmpeg -y -i voice.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 voice.mp3
```

## اللي بيطلع
ملف `voice.mp3` جاهز يتحط على الفيديو في `Video_Automation`.

## لو الصوت طلع سريع أو بطيء

بطّأ الكلام أو سرّعه من غير ما تغيّر الصوت:

```bash
# 1.15 = أبطأ شوية (مريح للشرح)
python3 -m piper_tts -m ar_JO-kareem-medium --input-file script.txt --length-scale 1.15 -f voice.wav

# 0.9 = أسرع شوية (مناسب للشورتس)
python3 -m piper_tts -m ar_JO-kareem-medium --input-file script.txt --length-scale 0.9 -f voice.wav
```

فيه كمان صوت تاني أخف: `ar_JO-kareem-low` (حجمه أصغر وتنزيله أسرع).

## لو الملفات مش لاقياها
الصوت بيتنزّل في الفولدر اللي إنت واقف فيه. لو نزّلته في مكان تاني، قول للبرنامج مكانه:

```bash
python3 -m piper_tts -m ar_JO-kareem-medium --data-dir /مسار/الفولدر --input-file script.txt -f voice.wav
```

## لو الحروف مطلعتش مظبوطة
ده مش عيب في الأداة، ده نص عربي مكتوب بترميز غلط. اتأكد إن ملف `script.txt` محفوظ UTF-8.
