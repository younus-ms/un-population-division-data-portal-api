# سكان الأمم المتحدة: مصر والعالم — تطبيق تحليل يعمل بلا إنترنت

![لقطة من البرنامج / Screenshot](shots/en_s1.png)

**أسئلة يجيبها:** هل يتوقف النمو قبل 2100؟ وأين يختلف التوقع عن الإسقاط؟
**Questions it answers:** Does growth stop before 2100, and where does the projection part company with the estimate?


**المصدر:** بوابة بيانات شعبة السكان بإدارة الشؤون الاقتصادية والاجتماعية بالأمم المتحدة (UN Population Division Data Portal)، التوقعات السكانية في العالم 2024 (World Population Prospects 2024)، مستخرجة من واجهة `https://population.un.org/dataportalapi/` بتاريخ 26 ديسمبر 2026.

**الترخيص كما نشرته الشعبة:** Creative Commons license CC BY 3.0 IGO.

**الاستشهاد المطلوب:** United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects: The 2024 Revision, custom data acquired via website.

## كيف تفتحه
افتح `index.html` بنقرة مزدوجة في أي متصفح حديث. الملف واحد ومستقل: البيانات والتحليلات كلها بداخله، ولا يجري أي اتصال بالشبكة عند التشغيل، ولا يستخدم أي مكتبة خارجية. الرسوم كلها SVG مكتوبة يدويًا.

## ما بداخله
- **ست شاشات:** نظرة عامة، السلاسل الزمنية، المقارنة، المحاكاة، 160 تحليلًا مرقّمًا، المصادر والمنهج.
- **عربية وإنجليزية** بالكامل، مع اتجاه RTL كامل للعربية، وزر لغة، واللغة الافتراضية تُحفظ في المتصفح.
- **شرح مبسّط قابل للطي** في كل شاشة وكل رسم وكل جدول: ما يقيسه، تشبيه من الحياة، من أين جاءت الأرقام، لماذا يهم.
- **160 تحليلًا مرقّمًا** في تسعة أقسام: لكل تحليل مؤشر ومكان وسنة وأرقام محسوبة، والصيغة بالأرقام المعوّضة، والافتراض، والاستنتاج.
- **أربع محاكيات**، كل واحدة تطبع صيغتها بالأرقام، وتوسم كل مخرج (مقيس/إسقاط)، وتحسب عكسيًا من هدف.
- **31 مكانًا:** مصر، 22 دولة عربية، الجيران، والعالم وأفريقيا وشمال أفريقيا وغرب آسيا وأفريقيا جنوب الصحراء.
- **29 مؤشرًا** من التوقعات السكانية، بما فيها السيناريوهات المرتفع والمنخفض والخصوبة الثابتة والهجرة الصفرية والزخم والإحلال الفوري لمصر والعالم وشمال أفريقيا.

## ما يجب معرفته عن البيانات (بصراحة)
1. **حد الإسقاط في الواجهة 2018:** حقل `EstimateMethod` يوسم السنوات من 2018 كإسقاط لمصر، مع أن تقديرات 2024 تصل رسميًا إلى 2023. التطبيق يتبع الحقل كما هو ويقول ذلك في كل مكان يظهر فيه.
2. **إجمالي الجنسين يأتي بكسور** (مثل 116,538,257.5) لأنه متوسط الذكور والإناث، وليس خطأ تقريب.
3. **لا يوجد تجميع «إقليم عربي» في المصدر.** كل رقم عربي إقليمي في هذا التطبيق محسوب بجمع 22 دولة عضو في جامعة الدول العربية، وموسوم بأنه محسوب هنا، وليس رقمًا رسميًا من الأمم المتحدة.
4. **سلاسل ناقصة:** بعض المؤشرات غير متاحة لكل الأماكن (مثل 66 معدل الهجرة الخام، 84 إعالة المسنين، 85 نسبة الدعم المحتمل). التحليلات التي تحتاجها لم تُنشأ بدلًا من تقديرها.
5. **البنية العمرية الخمسية** متاحة هنا لخمسة أماكن فقط (مصر، العالم، شمال أفريقيا، غرب آسيا، أفريقيا) وسبع سنوات (1950، 1980، 2000، 2024، 2050، 2075، 2100).
6. **الواجهة تتطلب رمز Bearer**؛ لا يمكن تنزيل البيانات بدون رمز صادر بالبريد من نموذج Generate Token. الرمز ليس مرفقًا في هذه الحزمة.

## ما تم التحقق منه
- سكربت تحقق مستقل (`verify.py` + `check.mjs`) لا يشترك في أي كود مع التطبيق: يعيد حساب 33 رقمًا من ملفات CSV الخام بمحلّل خاص به، ثم يقارنها بما تعرضه الصفحة فعليًا في Chrome بلا واجهة، بالعربية والإنجليزية: **58 من 58 نجحت**، و4 من 4 لشاشة السلاسل.
- فحص ذاتي يضغط كل شاشة وكل عنصر تحكم وكل تحليل في اللغتين: **صفر أخطاء JavaScript**.

## إعادة البناء
```
python3 prep.py        # raw/*.csv -> full.json + meta.json
python3 payload.py     # full.json -> payload.json (السلاسل المدمجة)
python3 analyses.py    # full.json -> analyses_partial.json (160 تحليلًا)
python3 build/build.py # payload + analyses + build/*.js -> index.html
```
لإعادة تنزيل الملفات الخام: `UNPD_TOKEN=<token> python3 fetch.py raw/` (الروابط الدقيقة في `fetch_urls.txt`).

---

# UN population: Egypt and the world — an offline analysis app

**Source:** UN Population Division Data Portal, World Population Prospects 2024, acquired from `https://population.un.org/dataportalapi/` on 26 December 2026.

**Licence as published:** Creative Commons license CC BY 3.0 IGO.

**Required citation:** United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects: The 2024 Revision, custom data acquired via website.

## Opening it
Double-click `index.html` in any modern browser. One self-contained file: data and analyses are embedded, no network call at run time, no external library, all charts hand-written SVG.

## What is inside
- **Six screens:** overview, series, comparison, simulation, 160 numbered analyses, sources and method.
- **Arabic and English** throughout, full RTL for Arabic, a language switch, and the default language saved in the browser.
- **A collapsed plain explanation** on every screen, chart and table: what it measures, an everyday analogy, where the numbers come from, why it matters.
- **160 numbered analyses** in nine sections; each gives an indicator, place, year and computed figures, the formula with the numbers substituted, the assumption and a conclusion.
- **Four simulations**; each prints its formula with the numbers, tags every output measured or projected, and solves backwards from a target.
- **31 places:** Egypt, the 22 Arab states, the neighbours, and the world, Africa, Northern Africa, Western Asia and Sub-Saharan Africa.
- **29 WPP indicators**, including the high, low, constant-fertility, zero-migration, momentum and instant-replacement variants for Egypt, the world and Northern Africa.

## What you must know about the data (plainly)
1. **The 2018 projection boundary:** the API's `EstimateMethod` field labels years from 2018 as Projection for Egypt, although the 2024 estimates nominally run to 2023. The app follows the field as published and says so wherever it matters.
2. **Both-sexes totals carry fractions** (e.g. 116,538,257.5) because they average male and female, not a rounding error.
3. **There is no UN "Arab region" aggregate.** Every Arab-region figure here is computed by summing the 22 Arab League member states, labelled as computed here, and is not an official UN figure.
4. **Missing series:** some indicators are not available for every place (e.g. 66 crude migration rate, 84 old-age dependency, 85 potential support ratio). Analyses that need them were not created rather than estimated.
5. **Five-year age structure** is available here for five places only (Egypt, world, Northern Africa, Western Asia, Africa) and seven years (1950, 1980, 2000, 2024, 2050, 2075, 2100).
6. **The API needs a Bearer token**; data cannot be downloaded without one issued by email from the Generate Token form. The token is not included in this package.

## What was verified
- An independent verifier (`verify.py` + `check.mjs`) sharing no code with the app: it recomputes 33 figures from the raw CSV with its own parser and compares them with what the page actually prints in headless Chrome, in both languages: **58 of 58 passed**, plus 4 of 4 on the series screen.
- A self-test clicking every screen, control and analysis in both languages: **zero JavaScript errors**.

## Rebuilding
```
python3 prep.py        # raw/*.csv -> full.json + meta.json
python3 payload.py     # full.json -> payload.json (the embedded series)
python3 analyses.py    # full.json -> analyses_partial.json (160 analyses)
python3 build/build.py # payload + analyses + build/*.js -> index.html
```
Re-download the raw files with `UNPD_TOKEN=<token> python3 fetch.py raw/` (exact URLs in `fetch_urls.txt`).

## لينكس / Linux

```bash
bash run.sh
```

البيانات غير مضمّنة هنا، فالسكربت يتأكد من بايثون ويترجم سكربتات البناء ويطبع أمر البناء `python3 scripts/fetch.py` بعد تنزيل البيانات من المصدر.

```bash
bash run.sh
```

The data is not included, so the script checks python3, compiles the build scripts and prints the build command `python3 scripts/fetch.py` to run after fetching the data from the source.
