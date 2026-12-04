"""مولّد تلقائياً — مكتبة johnnydep لـ APL.

مكتبة johnnydep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية johnnydep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JOHNNYDEP_FUNCS = {
    "جوهنيديب_دوت_جد_2_دوت": "johnnydep.dot.jd2dot",
    "جوهنيديب_دونلودير_دونلود_ديست": "johnnydep.downloader.download_dist",
    "جوهنيديب_كلي_مين": "johnnydep.cli.main",
    "جوهنيديب_لوجس_فورماتير": "johnnydep.logs.formatter",
    "جوهنيديب_لوجس_كونفيجور_تسجيل": "johnnydep.logs.configure_logging",
    "جوهنيديب_لوجس_ينتيرسيبت_هاندلير": "johnnydep.logs.InterceptHandler",
    "جوهنيديب_لوجس_ينتيرسيبت_هاندلير_يميت": "johnnydep.logs.InterceptHandler.emit",
    "جوهنيديب_ليب_جوهني_خطأ": "johnnydep.lib.JohnnyError",
    "جوهنيديب_ليب_جوهني_ديست": "johnnydep.lib.JohnnyDist",
    "جوهنيديب_ليب_جوهني_ديست_جلب_ور_إنشاء": "johnnydep.lib.JohnnyDist.get_or_create",
    "جوهنيديب_ليب_جوهني_ديست_سيرياليز": "johnnydep.lib.JohnnyDist.serialize",
    "جوهنيديب_ليب_جوهني_ديست_سيرياليس": "johnnydep.lib.JohnnyDist.serialise",
    "جوهنيديب_ليب_جوهني_ديست_فيرسيون_ينستاليد": "johnnydep.lib.JohnnyDist.version_installed",
    "جوهنيديب_ليب_جوهني_ديست_فيرسيونس_افيلابل": "johnnydep.lib.JohnnyDist.versions_available",
    "جوهنيديب_ليب_جين_تابل": "johnnydep.lib.gen_table",
    "جوهنيديب_ليب_جين_تري": "johnnydep.lib.gen_tree",
    "جوهنيديب_ليب_سطّح_ديبس": "johnnydep.lib.flatten_deps",
    "جوهنيديب_ليب_يملك_خطأ": "johnnydep.lib.has_error",
    "جوهنيديب_وتيل_الأقل_حديثاً_ذاكرة_مؤقتة_مدة_حياة": "johnnydep.util.lru_cache_ttl",
    "جوهنيديب_وتيل_بيثون_ينتيربريتير": "johnnydep.util.python_interpreter",
    "جوهنيديب_وتيل_سيركولار_ماركير": "johnnydep.util.CircularMarker",
    "جوهنيديب_ينف_تشيك_مين": "johnnydep.env_check.main",
}

JOHNNYDEP_CONSTS = {
}

IMPORT_MODULES = ['johnnydep', 'johnnydep.cli', 'johnnydep.dot', 'johnnydep.downloader', 'johnnydep.env_check', 'johnnydep.lib', 'johnnydep.logs', 'johnnydep.util']
IMPORT_CHECK = r"(?<![\w.])(?:johnnydep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JOHNNYDEP_HELP = [
    "# johnnydep - مكتبة johnnydep للغة APL",
]

_JOHNNYDEP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _johnnydep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JOHNNYDEP_CONSTS:
        return JOHNNYDEP_CONSTS[word]
    if word in JOHNNYDEP_FUNCS:
        return JOHNNYDEP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JOHNNYDEP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JOHNNYDEP_TOKEN.sub(_johnnydep_replace, text)
