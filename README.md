# مشكاة

تطبيق قرآن ومواقيت صلاة وأذكار، بيشتغل كموقع ويب يتثبت على الشاشة وكتطبيق أندرويد.

- `www/` كود التطبيق (صفحة واحدة).
- `www/quran.json` نص المصحف من حزمة [quran-json](https://www.npmjs.com/package/quran-json).
- `www/adhan.js` حساب المواقيت من مكتبة [adhan](https://www.npmjs.com/package/adhan).
- التلاوة الصوتية آية بآية من `cdn.islamic.network` (خدمة alquran.cloud).

## النشر
- كل دفعة على `main` بتنشر الموقع على GitHub Pages.
- وبتبني ملف APK وتحطه في صفحة Releases.

## تشغيل محلي
```
cd www && python3 -m http.server 8000
```
