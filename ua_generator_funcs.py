"""مولّد تلقائياً — مكتبة ua_generator لـ APL.

مكتبة ua_generator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ua_generator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UA_GENERATOR_FUNCS = {
    "وا_جينيراتور_بيانات_بروسيرس_تشروم_جلب_فيرسيون": "ua_generator.data.browsers.chrome.get_version",
    "وا_جينيراتور_بيانات_بروسيرس_سافاري_جلب_فيرسيون": "ua_generator.data.browsers.safari.get_version",
    "وا_جينيراتور_بيانات_بروسيرس_فيريفوكس_جلب_فيرسيون": "ua_generator.data.browsers.firefox.get_version",
    "وا_جينيراتور_بيانات_بروسيرس_يدج_جلب_فيرسيون": "ua_generator.data.browsers.edge.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_بيكسيل_جلب_فيرسيون": "ua_generator.data.platforms.android.android_pixel.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_سامسونج_جلب_فيرسيون": "ua_generator.data.platforms.android.android_samsung.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_كسياومي_جلب_فيرسيون": "ua_generator.data.platforms.android.android_xiaomi.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_اندرويد_وبو_جلب_فيرسيون": "ua_generator.data.platforms.android.android_oppo.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_اندرويد_جلب_فيرسيون": "ua_generator.data.platforms.android.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_لينوكس_جلب_فيرسيون": "ua_generator.data.platforms.linux.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_ماكوس_جلب_فيرسيون": "ua_generator.data.platforms.macos.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_نوافذ_جلب_فيرسيون": "ua_generator.data.platforms.windows.get_version",
    "وا_جينيراتور_بيانات_بلاتفورمس_يوس_جلب_فيرسيون": "ua_generator.data.platforms.ios.get_version",
    "وا_جينيراتور_بيانات_جينيراتور_جينيراتور": "ua_generator.data.generator.Generator",
    "وا_جينيراتور_بيانات_فيرسيون_اندرويد_فيرسيون": "ua_generator.data.version.AndroidVersion",
    "وا_جينيراتور_بيانات_فيرسيون_تشروميوم_فيرسيون": "ua_generator.data.version.ChromiumVersion",
    "وا_جينيراتور_بيانات_فيرسيون_سافاري_فيرسيون": "ua_generator.data.version.SafariVersion",
    "وا_جينيراتور_بيانات_فيرسيون_فيرسيون": "ua_generator.data.version.Version",
    "وا_جينيراتور_بيانات_فيرسيون_فيرسيون_إلى_صف": "ua_generator.data.version.Version.to_tuple",
    "وا_جينيراتور_بيانات_فيرسيون_فيرسيون_فورمات": "ua_generator.data.version.Version.format",
    "وا_جينيراتور_بيانات_فيرسيون_فيرسيون_مدى": "ua_generator.data.version.VersionRange",
    "وا_جينيراتور_بيانات_فيرسيون_فيرسيون_مدى_صفّي": "ua_generator.data.version.VersionRange.filter",
    "وا_جينيراتور_بيانات_فيرسيون_نوافذ_فيرسيون": "ua_generator.data.version.WindowsVersion",
    "وا_جينيراتور_بيانات_فيلتيرير_فيلتيرير": "ua_generator.data.filterer.Filterer",
    "وا_جينيراتور_بيانات_فيلتيرير_فيلتيرير_ابلي_خيارات": "ua_generator.data.filterer.Filterer.apply_options",
    "وا_جينيراتور_جينيرات": "ua_generator.generate",
    "وا_جينيراتور_خيارات_خيارات": "ua_generator.options.Options",
    "وا_جينيراتور_خيارات_خيارات_لاتيست_فيرسيون_حد": "ua_generator.options.Options.latest_version_limit",
    "وا_جينيراتور_سيرياليزاتيون_تش_براند_قائمة": "ua_generator.serialization.ch_brand_list",
    "وا_جينيراتور_سيرياليزاتيون_تش_قائمة": "ua_generator.serialization.ch_list",
    "وا_جينيراتور_سيرياليزاتيون_تش_منطقي": "ua_generator.serialization.ch_bool",
    "وا_جينيراتور_سيرياليزاتيون_تش_نص": "ua_generator.serialization.ch_string",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس": "ua_generator.client_hints.ClientHints",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_ارتشيتيكتور": "ua_generator.client_hints.ClientHints.get_architecture",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_براندس": "ua_generator.client_hints.ClientHints.get_brands",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بروسير_فيرسيون": "ua_generator.client_hints.ClientHints.get_browser_version",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بلاتفورم": "ua_generator.client_hints.ClientHints.get_platform",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بلاتفورم_فيرسيون": "ua_generator.client_hints.ClientHints.get_platform_version",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_بيتنيس": "ua_generator.client_hints.ClientHints.get_bitness",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_فورم_فاكتورس": "ua_generator.client_hints.ClientHints.get_form_factors",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_موبيل": "ua_generator.client_hints.ClientHints.get_mobile",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_موديل": "ua_generator.client_hints.ClientHints.get_model",
    "وا_جينيراتور_كلينت_هينتس_كلينت_هينتس_جلب_و_64": "ua_generator.client_hints.ClientHints.get_wow64",
    "وا_جينيراتور_نافيجاتور_نافيجاتور": "ua_generator.navigator.Navigator",
    "وا_جينيراتور_نافيجاتور_نافيجاتور_جلب": "ua_generator.navigator.Navigator.get",
    "وا_جينيراتور_هيديرس_هيديرس": "ua_generator.headers.Headers",
    "وا_جينيراتور_هيديرس_هيديرس_أضف": "ua_generator.headers.Headers.add",
    "وا_جينيراتور_هيديرس_هيديرس_اكسيبت_تش": "ua_generator.headers.Headers.accept_ch",
    "وا_جينيراتور_هيديرس_هيديرس_جلب": "ua_generator.headers.Headers.get",
    "وا_جينيراتور_هيديرس_هيديرس_ريسيت": "ua_generator.headers.Headers.reset",
    "وا_جينيراتور_وتيلس_تشويك": "ua_generator.utils.choice",
    "وا_جينيراتور_وسير_اجينت_وسير_اجينت": "ua_generator.user_agent.UserAgent",
}

UA_GENERATOR_CONSTS = {
}

IMPORT_MODULES = ['ua_generator', 'ua_generator.client_hints', 'ua_generator.data.browsers.chrome', 'ua_generator.data.browsers.edge', 'ua_generator.data.browsers.firefox', 'ua_generator.data.browsers.safari', 'ua_generator.data.filterer', 'ua_generator.data.generator', 'ua_generator.data.platforms.android', 'ua_generator.data.platforms.android.android_oppo', 'ua_generator.data.platforms.android.android_pixel', 'ua_generator.data.platforms.android.android_samsung', 'ua_generator.data.platforms.android.android_xiaomi', 'ua_generator.data.platforms.ios', 'ua_generator.data.platforms.linux', 'ua_generator.data.platforms.macos', 'ua_generator.data.platforms.windows', 'ua_generator.data.version', 'ua_generator.headers', 'ua_generator.navigator', 'ua_generator.options', 'ua_generator.serialization', 'ua_generator.user_agent', 'ua_generator.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ua_generator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UA_GENERATOR_HELP = [
    "# ua_generator - مكتبة ua_generator للغة APL",
]

_UA_GENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ua_generator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UA_GENERATOR_CONSTS:
        return UA_GENERATOR_CONSTS[word]
    if word in UA_GENERATOR_FUNCS:
        return UA_GENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UA_GENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UA_GENERATOR_TOKEN.sub(_ua_generator_replace, text)
