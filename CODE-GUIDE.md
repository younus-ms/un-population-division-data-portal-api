# دليل الكود — شرح كل جزء

## 1. خط الأنابيب (Python، يعمل مرة واحدة عند البناء)
| الملف | ما يفعله |
|---|---|
| `fetch_urls.txt` | سطر لكل ملف خام: الرابط الدقيق الذي نُزّل منه. 629 سطرًا. |
| `fetch.py` | يعيد تنزيل الملفات نفسها. يقرأ `UNPD_TOKEN` من البيئة ويضع `Authorization: Bearer …` على كل طلب، ثم يسمّي الملف من رقم المؤشر والمكان والسيناريو والسنوات. |
| `prep.py` | يقرأ `raw/*.csv` (فاصل الحقول `\|`، وأول سطر `sep =\|`) ويحوّل كل صف إلى `full.json`: مفتاح السلسلة `indicator\|location\|variant`، ثم `sex,age`، ثم `year -> [value, methodId]`. كما ينتج `meta.json` (الأماكن، المؤشرات، تسميات الأعمار). `methodId` 2 = تقدير، 3 = إسقاط. |
| `payload.py` | يقلّص `full.json` إلى `payload.json` الذي يُدمج في الصفحة: كل السنوات للأماكن الاثني عشر المحورية، وكل خمس سنوات للأماكن الأخرى، وقائمة بيضاء لأعمار المؤشرات الكبيرة (70 و86 و83 و84 و85 و77) حتى لا يتضخم الملف. |
| `analyses.py` | يحسب 160 تحليلًا. لكل تحليل: المؤشر والمكان والسنة، والأرقام المحسوبة، والصيغة بالأرقام المعوّضة، والافتراض، والاستنتاج — بالعربية والإنجليزية. كل رقم يأتي من `full.json`، ولا رقم مكتوب يدويًا. الأقسام s1..s9. |
| `verify.py` | تحقق مستقل: محلّل CSV خاص به، بلا أي كود مشترك مع `prep.py` أو التطبيق. يعيد حساب 33 رقمًا ويكتب `verify_cases.json`. |
| `build/build.py` | يجمع `head.html` + `app1..app4.js` + `payload.json` + `analyses_partial.json` في `index.html` واحد. |
| `check.mjs` | يفتح الصفحة في Chrome بلا واجهة عبر CDP، ويقرأ نص كل بطاقة تحليل من الـDOM ويقارنها بأرقام `verify.py`. |
| `harness.mjs` | يضغط كل شاشة في اللغتين، ويجمع أخطاء JavaScript، ويأخذ لقطات الشاشة. |

## 2. الصفحة (JavaScript، تعمل في المتصفح)
| الملف | ما يفعله |
|---|---|
| `head.html` | البنية وCSS: شريط علوي ثابت، بطاقات، شبكة مؤشرات، صناديق «شرح مبسّط» القابلة للطي، أنماط الجداول والوسوم. لا خطوط ولا أنماط خارجية. |
| `app1.js` | الحالة العامة (`lang`)، قاموس النصوص `T`، قاموس الشروح `EX` (أربعة أجزاء لكل شاشة)، دوال الوصول إلى البيانات (`ser`, `met`, `valAt`, `projStart`)، والتنسيق (`fmt`, `pct`, `cfmt`) مع عزل ثنائي الاتجاه حتى لا ينقلب السالب في RTL، والرسوم: `lineChart` (محاور وشبكة وخطوط متصلة/متقطعة وأساطير)، `barChart`، `pyramid`. |
| `app2.js` | شاشة النظرة العامة (مؤشرات رئيسية + مسار السكان + نصيب مصر من العالم + الخصوبة وتوقع الحياة + الهرم)، شاشة السلاسل (اختيار المكان والمؤشر، فصل التقدير عن الإسقاط، جدول القيم، تنزيل CSV عبر data-URI بلا شبكة)، شاشة المقارنة (ترتيب أفقي وجدول). |
| `app3.js` | المحاكاة: `sim1` بناء 2024 من مكوّنات 2000-2023، `sim2` معدلات 2024 ثابتة حتى 2050 + عكسي للهجرة المطلوبة، `sim3` الخصوبة المستنتجة من هدف سكاني عبر مروحة السيناريوهات، `sim4` سنة عبور الخصوبة لهدف + التغير السنوي المطلوب. كل مخرج يحمل وسم `measured` أو `projected`. |
| `app4.js` | شاشة التحليلات (تجميع بالأقسام، بحث نصي، بطاقة لكل تحليل)، شاشة المصادر (الاستشهاد، الترخيص، نقاط البيانات، المنهج)، والموجّه `render()` الذي يرسم الشريط والشاشة الحالية، و`setLang()` الذي يحفظ اللغة في `localStorage`. |

## 3. قرارات تصميم تخص الصدق
- **لا تصحيح صامت:** إن غاب مؤشر لبلد، لا يُقدَّر ولا يُستبدل؛ التحليل لا يُنشأ.
- **الوسم المزدوج:** كل قيمة تُعرض مع طريقة المصدر (تقدير/إسقاط) حيث تتوفر، وكل مخرج محاكاة موسوم صراحة.
- **الحدود معلنة:** التجمع العربي محسوب وموسوم، وحد 2018 مذكور في الشاشة وفي كل تحليل يقع عليه.
- **لا اتصال شبكي:** لا `fetch` ولا `XMLHttpRequest` في الملف النهائي؛ التنزيل الوحيد ممكن هو data-URI محلي لجداول CSV.

---

# Code guide — what each part does

## 1. The pipeline (Python, runs once at build time)
| File | What it does |
|---|---|
| `fetch_urls.txt` | One line per raw file: the exact URL it came from. 629 lines. |
| `fetch.py` | Re-downloads the same files. Reads `UNPD_TOKEN` from the environment, sets `Authorization: Bearer …` on every request, and names each file by indicator, location, variant and year range. |
| `prep.py` | Parses `raw/*.csv` (field separator `\|`, first line `sep =\|`) into `full.json`: series key `indicator\|location\|variant`, then `sex,age`, then `year -> [value, methodId]`. Also writes `meta.json` (places, indicators, age labels). `methodId` 2 = estimate, 3 = projection. |
| `payload.py` | Trims `full.json` into `payload.json`, the series embedded in the page: all years for the twelve focus places, every fifth year for the rest, and an age whitelist for the large indicators (70, 86, 83, 84, 85, 77) so the file stays small. |
| `analyses.py` | Computes the 160 analyses. Each carries indicator, place, year, the computed figures, the formula with the numbers substituted, the assumption and the conclusion, in Arabic and English. Every figure comes from `full.json`; none is typed by hand. Sections s1..s9. |
| `verify.py` | Independent check: its own CSV parser, no code shared with `prep.py` or the app. Recomputes 33 figures and writes `verify_cases.json`. |
| `build/build.py` | Concatenates `head.html` + `app1..app4.js` + `payload.json` + `analyses_partial.json` into one `index.html`. |
| `check.mjs` | Opens the page in headless Chrome over CDP, reads each analysis card's text from the DOM and compares it with the `verify.py` figures. |
| `harness.mjs` | Clicks every screen in both languages, collects JavaScript errors and takes the screenshots. |

## 2. The page (JavaScript, runs in the browser)
| File | What it does |
|---|---|
| `head.html` | Structure and CSS: sticky header, cards, KPI grid, collapsible explanation boxes, table and tag styles. No external fonts or stylesheets. |
| `app1.js` | Global state (`lang`), the text dictionary `T`, the explanation dictionary `EX` (four parts per screen), data access (`ser`, `met`, `valAt`, `projStart`), formatting (`fmt`, `pct`, `cfmt`) with bidi isolation so a negative sign does not flip in RTL, and the charts: `lineChart` (axes, grid, solid/dashed lines, legend), `barChart`, `pyramid`. |
| `app2.js` | Overview screen (headline figures, population path, Egypt's world share, fertility and life expectancy, the age pyramid), series screen (place and indicator pickers, estimate/projection split, values table, CSV download through a data URI with no network), comparison screen (ranked bars and a table). |
| `app3.js` | Simulations: `sim1` builds 2024 from the 2000-2023 components, `sim2` holds 2024 rates to 2050 and solves the required migration backwards, `sim3` derives the fertility implied by a population target across the variant fan, `sim4` finds the crossing year for a fertility target and the annual change needed. Every output is tagged `measured` or `projected`. |
| `app4.js` | Analyses screen (grouped by section, text search, one card per analysis), sources screen (citation, licence, data notes, method), the `render()` router that draws the header and the current screen, and `setLang()` which saves the language in `localStorage`. |

## 3. Design decisions about honesty
- **No silent correction:** if an indicator is missing for a country it is neither estimated nor substituted; the analysis is simply not created.
- **Double tagging:** every value is shown with the source's own method (estimate/projection) where available, and every simulation output is tagged explicitly.
- **Limits are stated:** the Arab aggregate is computed and labelled, and the 2018 boundary is named on the sources screen and in every analysis that falls on it.
- **No network at run time:** no `fetch` and no `XMLHttpRequest` in the final file; the only download offered is a local data-URI CSV.
