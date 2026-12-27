# سجل العمل — LOG

## 26 ديسمبر 2026

**21:53** بدأ العمل. المصدر: بوابة بيانات شعبة السكان (WPP 2024). فحصت مجلد Open Data على Drive: 66 عنصرًا، وفيه مجلد سابق «توقعات السكان — UN World Population Prospects 2024» مبني من ملفات WPP مباشرة؛ هذا المشروع مختلف: يستخدم واجهة Data Portal API نفسها.

**21:54** `indicators` و`locations` تعمل بلا رمز، لكن `data/*` يرد 401. الصفحة الرسمية تقول إن نقاط البيانات تحتاج رمز Bearer.

**21:55** أنشأت الرمز من نموذج Generate Token في البوابة بحساب  (Turnstile اجتازه المتصفح تلقائيًا)، وقرأت الرمز من البريد. الرمز صالح سنة. لا يُدرج الرمز في أي ملف مُسلَّم.

**21:56** اكتشاف مهم: `tools web_fetch` لا يستطيع إرسال ترويسة Authorization، والواجهة لا تقبل الرمز كوسيط في الرابط (`access_token` يرد 401). لذلك نُزّلت كل الملفات عبر تنفيذ `fetch` داخل المتصفح السحابي (نفس أصل النطاق) وإرجاع النص إلى القرص. هذا موثق في `fetch.py` كبديل يعمل من أي جهاز.

**21:57–22:12** تنزيل 629 ملف CSV خام (561,740 صفًا) لـ31 مكانًا و29 مؤشرًا، مع سيناريوهات الإسقاط لمصر والعالم وشمال أفريقيا.

**22:13** تحليل أولي كشف خطأين في فهمي للبيانات، صُحّحا:
1. عمود `TimeId` ليس السنة؛ السنة في `TimeLabel`. أول تمرير ربط القيم بسنوات خطأ.
2. التمييز بين التقدير والإسقاط ليس في `EstimateType` (دائمًا "Model-based Estimates") بل في `EstimateMethod` (Interpolation/Projection).

**22:19** 160 تحليلًا مرقّمًا في تسعة أقسام، بلا فراغات (كل رقم محسوب من السلسلة).

**22:27** بناء `index.html` (3.6 ميغابايت). أول تشغيل في Chrome كشف خطأ صياغة JavaScript (شرطة مائلة زائدة قبل علامة اقتباس) عطّل الصفحة كلها — أُصلح.

**22:29** مراجعة بصرية للقطات: محور السنة كان يزدحم، ومحور القيم كان يعرض أرقامًا طويلة، والهرم العمري كانت تسمياته فوق الأعمدة. أُصلح: تنسيق مختصر (مليار/مليون)، محطات سنة أقل، خلفية بيضاء لتسميات الهرم، ورسم منفصل لنصيب مصر من سكان العالم بعد أن كان خط العالم يفلطح خطوط مصر وشمال أفريقيا.

**22:31** إصلاح تنسيق الأرقام: كان التحقق يفشل في 18 حالة لأن التطبيق يستخدم تقريب نصف-إلى-زوجي (Python) والمحقق نصف-إلى-أعلى. وُحّد التقريب إلى ROUND_HALF_UP.

**22:32** خطأ حقيقي في الحزمة: قائمة الأعمار المسموحة لمؤشر صافي الهجرة (65) كانت تقارن رقم العمر بدل رقم الجنس، فحُذفت كل صفوف الهجرة من البيانات المدمجة، وظهرت المحاكاة 1 بصافي هجرة صفر والمحاكاة 2 بمعدل هجرة «—». أُصلح وأُعيد البناء.

**22:33** خطأ ثانٍ: المحاكاة 3 كانت تقرأ السيناريو المتوسط من المعرّف 4 بينما السيناريو المتوسط المدمج يحمل المعرّف 0، فظهر «—» وخرجت خصوبة مستنتجة غير صحيحة. أُصلح.

**22:35** إصلاح اتجاه الأرقام السالبة في RTL (كانت تظهر «666,377-») بعزل ثنائي الاتجاه حول كل رقم.

**22:40** مراجعة شاشة التحليلات كشفت خطأين: عمود القيمة كان فارغًا (كان يقرأ تسمية الصف الإنجليزية بدل القيمة)، والصيغ الرياضية كانت تُعاد ترتيبها في سياق RTL. أُصلح الاثنان (فهرس القيمة حسب اللغة، و`unicode-bidi: plaintext` للصيغ).

**22:41** عزل كل رقم داخل النصوص العربية بعلامات اتجاه حتى لا تنقلب النسب والسالبة، وإحاطة الاستشهاد والرابط والترخيص بسياق LTR في شاشة المصادر.

**22:42** التحقق النهائي: 58 من 58 مقارنة رقمية نجحت في اللغتين، و4 من 4 لشاشة السلاسل، وصفر أخطاء JavaScript في 12 شاشة/لغة.

## ما لم يُتحقق منه
- لم أختبر التطبيق على متصفح قديم (Internet Explorer أو Safari قبل 2020) ولا على شاشة هاتف صغيرة؛ اللقطات من Chrome بمقاس 1440 بكسل.
- الأرقام العربية في الواجهة تُعرض بالأرقام اللاتينية (1,234) لا الهندية (١٢٣٤) — اختيار لا خطأ.
- لم أتحقق من كل 629 ملفًا صفًا بصف؛ التحقق يغطي 33 رقمًا في 29 تحليلًا من ملفات مستقلة.

---

# Work log — LOG

## 26 December 2026

**21:53** Started. Source: the Population Division Data Portal (WPP 2024). The Open Data folder on Drive holds 66 items, including an earlier "UN World Population Prospects 2024" project built from the WPP bulk files; this project is different: it uses the Data Portal API itself.

**21:54** `indicators` and `locations` answer without a token, but `data/*` returns 401. The portal states that data endpoints need a Bearer token.

**21:55** Created the token from the portal's Generate Token form with  (the Turnstile challenge cleared itself), and read the token from the mailbox. Valid one year. The token is not included in any delivered file.

**21:56** Important finding: `web_fetch` cannot send an Authorization header, and the API does not accept the token as a query parameter (`access_token` returns 401). All files were therefore downloaded by running `fetch` inside the cloud browser (same origin) and writing the text to disk. `fetch.py` documents the equivalent that works from any machine.

**21:57–22:12** Downloaded 629 raw CSV files (561,740 rows) across 31 places and 29 indicators, including projection variants for Egypt, the world and Northern Africa.

**22:13** First parse exposed two mistakes of mine, both fixed: (1) `TimeId` is not the year — the year is `TimeLabel`; my first pass bound values to the wrong years. (2) The estimate/projection distinction is not in `EstimateType` (always "Model-based Estimates") but in `EstimateMethod` (Interpolation/Projection).

**22:19** 160 numbered analyses in nine sections, with no gaps: every figure is computed from a series.

**22:27** Built `index.html` (3.6 MB). The first headless run exposed a JavaScript syntax error (a doubled backslash before a quote) that broke the whole page; fixed.

**22:29** Visual review of the screenshots: year axis too crowded, value axis printing long numbers, pyramid labels sitting on the bars. Fixed: compact axis format (billion/million), fewer year ticks, white backing behind pyramid labels, and a separate chart for Egypt's world share after the world line flattened Egypt and Northern Africa.

**22:31** Number formatting: 18 verification cases failed because the app rounded half-to-even (Python) while the verifier rounded half-up. Standardised on ROUND_HALF_UP.

**22:32** A real packaging bug: the age whitelist for net migration (indicator 65) compared an age id against a sex id, so every migration row was dropped from the embedded data — simulation 1 showed zero net migration and simulation 2 showed "—". Fixed and rebuilt.

**22:33** Second bug: simulation 3 read the median variant from id 4 while the embedded median carries id 0, so it printed "—" and produced a wrong implied fertility. Fixed.

**22:35** Fixed negative numbers flipping in RTL ("666,377-") by isolating every number bidi-wise.

**22:40** Reviewing the analyses screen exposed two bugs: the value column was empty (it read the English row label instead of the value), and the formulas were reordered in RTL. Both fixed (value index by language, `unicode-bidi: plaintext` for formulas).

**22:41** Isolated every number inside Arabic prose with direction marks so percentages and negatives stop flipping, and wrapped the citation, URL and licence on the sources screen in an LTR context.

**22:36** Final verification: 58 of 58 numeric comparisons passed in both languages, 4 of 4 on the series screen, zero JavaScript errors across 12 screen/language combinations.

## Not verified
- Not tested on an old browser (Internet Explorer, Safari before 2020) or a small phone screen; screenshots are Chrome at 1440 px.
- Interface numbers render as Latin digits (1,234), not Arabic-Indic (١٢٣٤): a choice, not a defect.
- Not every one of the 629 files was checked row by row; verification covers 33 figures across 29 analyses, each recomputed from the raw files independently.
