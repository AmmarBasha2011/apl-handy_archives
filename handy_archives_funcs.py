"""مولّد تلقائياً — مكتبة handy_archives لـ APL.

مكتبة handy_archives للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية handy_archives، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HANDY_ARCHIVES_FUNCS = {
    "هاندي_ارتشيفيس_اضمم_ملف": "handy_archives.ZipFile",
    "هاندي_ارتشيفيس_اضمم_ملف_اقرأ_بايتات": "handy_archives.ZipFile.read_bytes",
    "هاندي_ارتشيفيس_اضمم_ملف_اقرأ_نص": "handy_archives.ZipFile.read_text",
    "هاندي_ارتشيفيس_اضمم_ملف_اكتب_ملف": "handy_archives.ZipFile.write_file",
    "هاندي_ارتشيفيس_اضمم_ملف_يكستراكتفيل": "handy_archives.ZipFile.extractfile",
    "هاندي_ارتشيفيس_تار_ملف": "handy_archives.TarFile",
    "هاندي_ارتشيفيس_تار_ملف_افتح": "handy_archives.TarFile.open",
    "هاندي_ارتشيفيس_تار_ملف_اقرأ_بايتات": "handy_archives.TarFile.read_bytes",
    "هاندي_ارتشيفيس_تار_ملف_اقرأ_نص": "handy_archives.TarFile.read_text",
    "هاندي_ارتشيفيس_تار_ملف_اكتب_ملف": "handy_archives.TarFile.write_file",
    "هاندي_ارتشيفيس_تار_ملف_يكستراكت": "handy_archives.TarFile.extract",
    "هاندي_ارتشيفيس_تار_ملف_يكستراكتال": "handy_archives.TarFile.extractall",
    "هاندي_ارتشيفيس_تار_ملف_يكستراكتفيل": "handy_archives.TarFile.extractfile",
    "هاندي_ارتشيفيس_هل_تارفيل": "handy_archives.is_tarfile",
    "هاندي_ارتشيفيس_ونباك_ارتشيف": "handy_archives.unpack_archive",
}

HANDY_ARCHIVES_CONSTS = {
    "هاندي_ارتشيفيس_TYPE_تشيكينج": "handy_archives.TYPE_CHECKING",
}

IMPORT_MODULES = ['handy_archives']
IMPORT_CHECK = r"(?<![\w.])(?:handy_archives)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HANDY_ARCHIVES_HELP = [
    "# handy_archives - مكتبة handy_archives للغة APL",
]

_HANDY_ARCHIVES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _handy_archives_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HANDY_ARCHIVES_CONSTS:
        return HANDY_ARCHIVES_CONSTS[word]
    if word in HANDY_ARCHIVES_FUNCS:
        return HANDY_ARCHIVES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HANDY_ARCHIVES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HANDY_ARCHIVES_TOKEN.sub(_handy_archives_replace, text)
