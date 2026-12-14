# تمبلت: ظبّط مقاسات مجموعة صور مرة واحدة

## إمتى تستخدمه
عندك صور كتير بأحجام مختلفة، وعايزهم كلهم مقاس واحد (مثلاً ١٠٨٠×١٩٢٠ للشورتس).

## الخطوات

**١) حط الصور في فولدر لوحده**، وافتح الترمنال جواه.

**٢) شوف الأمر ده قبل ما تشغّله** — بيعمل نسخ في فولدر تاني وبيحافظ على الأصل:

```bash
mkdir -p out
magick mogrify -path out -resize 1080x1920^ -gravity center -extent 1080x1920 -quality 90 *.jpg
```

اللي بيحصل:
- `-resize 1080x1920^` — بيكبّر الصورة تغطي المقاس كله من غير ما يمدّها.
- `-gravity center -extent 1080x1920` — بيقص الزيادة من النص بالظبط.
- `-quality 90` — جودة كويسة وحجم معقول.

**٣) خلفية بيضا لصور المنتجات:**

```bash
magick mogrify -path out -background white -alpha remove -alpha off *.png
```

## لو الأمر `magick` مش موجود
يبقى عندك نسخة قديمة من ImageMagick. استخدم `convert` و `mogrify` بدل `magick mogrify`:

```bash
mogrify -path out -resize 1080x1920^ -gravity center -extent 1080x1920 *.jpg
```
