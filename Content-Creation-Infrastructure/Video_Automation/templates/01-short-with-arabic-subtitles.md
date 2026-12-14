# تمبلت: شورت بترجمة عربية محروقة

## إمتى تستخدمه
عندك فيديو (تصوير أو تسجيل شاشة) وعايز ترجمة عربية ظاهرة جواه، مش ملف منفصل.

## اللي محتاجه
1. الفيديو: `video.mp4`
2. ملف الترجمة: `subs.srt` — إزاي تجيبه؟ من `Audio/templates/02-transcribe-and-clean.md`.
3. FFmpeg متسطّب.

## الخطوات

**١) حط الملفين في فولدر واحد وافتح الترمنال جواه.**

**٢) راجع الترجمة الأول.** افتح `subs.srt` بأي محرر نصوص واقرا. أي غلطة إملائية هتتحرق على الفيديو ومش هتعرف تشيلها بعدين غير بإعادة الشغل.

**٣) احرق الترجمة:**

```bash
ffmpeg -y -i video.mp4 -vf "subtitles=subs.srt:force_style='FontName=Arial,FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" -c:v libx264 -crf 20 -preset veryfast -c:a copy out.mp4
```

**٤) شوف الناتج** `out.mp4` قبل ما ترفعه.

## معنى الأرقام (لو حبيت تغيّر)

| الإعداد | بيعمل إيه |
|---|---|
| `FontSize=16` | حجم الخط. كبّره لـ 20 لو الفيديو رأسياً |
| `MarginV=60` | المسافة من تحت. زوّدها لو الكلام واقع على وش حد |
| `Alignment=2` | النص في النص تحت |
| `Outline=2` | حدود سودا حوالين الحروف، بتخليها تتقري على أي خلفية |
| `-crf 20` | الجودة. أقل = أوضح وأكبر. ١٨ كويس جداً |

## لو الفيديو راسي (٩:١٦)
زود القص في نفس الأمر، قبل الترجمة:

```bash
ffmpeg -y -i video.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,subtitles=subs.srt:force_style='FontName=Arial,FontSize=20,Outline=2,Alignment=2,MarginV=120'" -c:v libx264 -crf 20 -preset veryfast -c:a copy out.mp4
```

## لو الحروف طلعت مقطعة أو مش متوصلة
معناها الخط اللي على جهازك مش بيدعم العربي. نزّل خط عربي زي **Cairo** أو **Noto Naskh Arabic**، وسطّبه على النظام، وبعدها غيّر `FontName=Arial` لـ `FontName=Cairo`.

## لو ظهرلك خطأ `Unable to open subs.srt`
إنت مش في نفس الفولدر. اكتب `cd` بعدها مسار الفولدر، وبعدها شغّل الأمر تاني.
