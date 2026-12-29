Last updated: 2026-12-04

# مكتبة ua_generator للغة APL

مكتبة ua_generator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ua_generator`.

## التثبيت

```
عمار مكتبة تحميل ua_generator
```

أو من داخل مشروعك:

```apl
استورد ua_generator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ua_generator`، فلازم تكون متسطبة:

```
pip install ua-generator
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وا_جينيراتور_بيانات_بروسيرس_تشروم_جلب_فيرسيون` | `ua_generator.data.browsers.chrome.get_version` | دالة |
| `وا_جينيراتور_بيانات_بروسيرس_سافاري_جلب_فيرسيون` | `ua_generator.data.browsers.safari.get_version` | دالة |
| `وا_جينيراتور_بيانات_بروسيرس_فيريفوكس_جلب_فيرسيون` | `ua_generator.data.browsers.firefox.get_version` | دالة |
| `وا_جينيراتور_بيانات_بروسيرس_يدج_جلب_فيرسيون` | `ua_generator.data.browsers.edge.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_بيكسيل_جلب_فيرسيون` | `ua_generator.data.platforms.android.android_pixel.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_سامسونج_جلب_فيرسيون` | `ua_generator.data.platforms.android.android_samsung.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_كسياومي_جلب_فيرسيون` | `ua_generator.data.platforms.android.android_xiaomi.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_وبو_جلب_فيرسيون` | `ua_generator.data.platforms.android.android_oppo.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_جلب_فيرسيون` | `ua_generator.data.platforms.android.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_لينوكس_جلب_فيرسيون` | `ua_generator.data.platforms.linux.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_ماكوس_جلب_فيرسيون` | `ua_generator.data.platforms.macos.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_نوافذ_جلب_فيرسيون` | `ua_generator.data.platforms.windows.get_version` | دالة |
| `وا_جينيراتور_بيانات_بلاتفورمس_يوس_جلب_فيرسيون` | `ua_generator.data.platforms.ios.get_version` | دالة |
| `وا_جينيراتور_بيانات_جينيراتور_جينيراتور` | `ua_generator.data.generator.Generator` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_اندرويد_فيرسيون` | `ua_generator.data.version.AndroidVersion` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_تشروميوم_فيرسيون` | `ua_generator.data.version.ChromiumVersion` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_سافاري_فيرسيون` | `ua_generator.data.version.SafariVersion` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_فيرسيون` | `ua_generator.data.version.Version` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_فيرسيون_إلى_صف` | `ua_generator.data.version.Version.to_tuple` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_فيرسيون_فورمات` | `ua_generator.data.version.Version.format` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_فيرسيون_مدى` | `ua_generator.data.version.VersionRange` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_فيرسيون_مدى_صفّي` | `ua_generator.data.version.VersionRange.filter` | دالة |
| `وا_جينيراتور_بيانات_فيرسيون_نوافذ_فيرسيون` | `ua_generator.data.version.WindowsVersion` | دالة |
| `وا_جينيراتور_بيانات_فيلتيرير_فيلتيرير` | `ua_generator.data.filterer.Filterer` | دالة |
| `وا_جينيراتور_بيانات_فيلتيرير_فيلتيرير_ابلي_خيارات` | `ua_generator.data.filterer.Filterer.apply_options` | دالة |
| `وا_جينيراتور_جينيرات` | `ua_generator.generate` | دالة |
| `وا_جينيراتور_خيارات_خيارات` | `ua_generator.options.Options` | دالة |
| `وا_جينيراتور_خيارات_خيارات_لاتيست_فيرسيون_حد` | `ua_generator.options.Options.latest_version_limit` | دالة |
| `وا_جينيراتور_سيرياليزاتيون_تش_براند_قائمة` | `ua_generator.serialization.ch_brand_list` | دالة |
| `وا_جينيراتور_سيرياليزاتيون_تش_قائمة` | `ua_generator.serialization.ch_list` | دالة |
| `وا_جينيراتور_سيرياليزاتيون_تش_منطقي` | `ua_generator.serialization.ch_bool` | دالة |
| `وا_جينيراتور_سيرياليزاتيون_تش_نص` | `ua_generator.serialization.ch_string` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس` | `ua_generator.client_hints.ClientHints` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_ارتشيتيكتور` | `ua_generator.client_hints.ClientHints.get_architecture` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_براندس` | `ua_generator.client_hints.ClientHints.get_brands` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بروسير_فيرسيون` | `ua_generator.client_hints.ClientHints.get_browser_version` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بلاتفورم` | `ua_generator.client_hints.ClientHints.get_platform` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بلاتفورم_فيرسيون` | `ua_generator.client_hints.ClientHints.get_platform_version` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بيتنيس` | `ua_generator.client_hints.ClientHints.get_bitness` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_فورم_فاكتورس` | `ua_generator.client_hints.ClientHints.get_form_factors` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_موبيل` | `ua_generator.client_hints.ClientHints.get_mobile` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_موديل` | `ua_generator.client_hints.ClientHints.get_model` | دالة |
| `وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_و_64` | `ua_generator.client_hints.ClientHints.get_wow64` | دالة |
| `وا_جينيراتور_نافيجاتور_نافيجاتور` | `ua_generator.navigator.Navigator` | دالة |
| `وا_جينيراتور_نافيجاتور_نافيجاتور_جلب` | `ua_generator.navigator.Navigator.get` | دالة |
| `وا_جينيراتور_هيديرس_هيديرس` | `ua_generator.headers.Headers` | دالة |
| `وا_جينيراتور_هيديرس_هيديرس_أضف` | `ua_generator.headers.Headers.add` | دالة |
| `وا_جينيراتور_هيديرس_هيديرس_اكسيبت_تش` | `ua_generator.headers.Headers.accept_ch` | دالة |
| `وا_جينيراتور_هيديرس_هيديرس_جلب` | `ua_generator.headers.Headers.get` | دالة |
| `وا_جينيراتور_هيديرس_هيديرس_ريسيت` | `ua_generator.headers.Headers.reset` | دالة |
| `وا_جينيراتور_وتيلس_تشويك` | `ua_generator.utils.choice` | دالة |
| `وا_جينيراتور_وسير_اجينت_وسير_اجينت` | `ua_generator.user_agent.UserAgent` | دالة |
