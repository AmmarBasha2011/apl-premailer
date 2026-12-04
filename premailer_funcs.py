"""مولّد تلقائياً — مكتبة premailer لـ APL.

مكتبة premailer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية premailer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREMAILER_FUNCS = {
    "بريميلير_بريميلير_بريميلير": "premailer.premailer.Premailer",
    "بريميلير_بريميلير_بريميلير_ترانسفورم": "premailer.premailer.Premailer.transform",
    "بريميلير_بريميلير_بريميلير_خطأ": "premailer.premailer.PremailerError",
    "بريميلير_بريميلير_بريميلير_سيكس_كولور": "premailer.premailer.Premailer.six_color",
    "بريميلير_بريميلير_ترانسفورم": "premailer.premailer.transform",
    "بريميلير_بريميلير_جلب_ور_إنشاء_رأس": "premailer.premailer.get_or_create_head",
    "بريميلير_بريميلير_كابيتاليز_عشري_مارجين": "premailer.premailer.capitalize_float_margin",
    "بريميلير_بريميلير_ماك_يمبورتانت": "premailer.premailer.make_important",
    "بريميلير_بريميلير_يكستيرنال_ملف_لودينج_خطأ": "premailer.premailer.ExternalFileLoadingError",
    "بريميلير_بريميلير_يكستيرنال_نوت_فاوند_خطأ": "premailer.premailer.ExternalNotFoundError",
    "بريميلير_ذاكرة_مؤقتة_فونكتيون_ذاكرة_مؤقتة": "premailer.cache.function_cache",
    "بريميلير_ميرج_ستيل_فورمات_قيمة": "premailer.merge_style.format_value",
    "بريميلير_ميرج_ستيل_كستيكست_إلى_أزواج": "premailer.merge_style.csstext_to_pairs",
    "بريميلير_ميرج_ستيل_ميرج_ستيليس": "premailer.merge_style.merge_styles",
}

PREMAILER_CONSTS = {
    "بريميلير_ذاكرة_مؤقتة_TTL_CACHE_مهلة": "premailer.cache.TTL_CACHE_TIMEOUT",
    "بريميلير_ذاكرة_مؤقتة_افتراضي_CACHE_أقصى_حجم": "premailer.cache.DEFAULT_CACHE_MAXSIZE",
}

IMPORT_MODULES = ['premailer', 'premailer.cache', 'premailer.merge_style', 'premailer.premailer']
IMPORT_CHECK = r"(?<![\w.])(?:premailer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREMAILER_HELP = [
    "# premailer - مكتبة premailer للغة APL",
]

_PREMAILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _premailer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREMAILER_CONSTS:
        return PREMAILER_CONSTS[word]
    if word in PREMAILER_FUNCS:
        return PREMAILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREMAILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREMAILER_TOKEN.sub(_premailer_replace, text)
