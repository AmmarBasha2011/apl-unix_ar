"""مولّد تلقائياً — مكتبة unix_ar لـ APL.

مكتبة unix_ar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unix_ar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIX_AR_FUNCS = {
    "ونيكس_ار_ار_معلومات": "unix_ar.ArInfo",
    "ونيكس_ار_ار_معلومات_توبوفير": "unix_ar.ArInfo.tobuffer",
    "ونيكس_ار_ار_معلومات_فرومبوفير": "unix_ar.ArInfo.frombuffer",
    "ونيكس_ار_ار_معلومات_وبداتيفرومديسك": "unix_ar.ArInfo.updatefromdisk",
    "ونيكس_ار_ار_ملف": "unix_ar.ArFile",
    "ونيكس_ار_ار_ملف_أضف": "unix_ar.ArFile.add",
    "ونيكس_ار_ار_ملف_أغلق": "unix_ar.ArFile.close",
    "ونيكس_ار_ار_ملف_ادفيل": "unix_ar.ArFile.addfile",
    "ونيكس_ار_ار_ملف_افتح": "unix_ar.ArFile.open",
    "ونيكس_ار_ار_ملف_جيتينفو": "unix_ar.ArFile.getinfo",
    "ونيكس_ار_ار_ملف_يكستراكت": "unix_ar.ArFile.extract",
    "ونيكس_ار_ار_ملف_يكستراكتال": "unix_ar.ArFile.extractall",
    "ونيكس_ار_ار_ملف_يكستراكتفيل": "unix_ar.ArFile.extractfile",
    "ونيكس_ار_ار_ملف_ينفوليست": "unix_ar.ArFile.infolist",
    "ونيكس_ار_افتح": "unix_ar.open",
    "ونيكس_ار_وتف_8": "unix_ar.utf8",
}

UNIX_AR_CONSTS = {
    "ونيكس_ار_تشونكسيز": "unix_ar.CHUNKSIZE",
}

IMPORT_MODULES = ['unix_ar']
IMPORT_CHECK = r"(?<![\w.])(?:unix_ar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIX_AR_HELP = [
    "# unix_ar - مكتبة unix_ar للغة APL",
]

_UNIX_AR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unix_ar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIX_AR_CONSTS:
        return UNIX_AR_CONSTS[word]
    if word in UNIX_AR_FUNCS:
        return UNIX_AR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIX_AR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIX_AR_TOKEN.sub(_unix_ar_replace, text)
