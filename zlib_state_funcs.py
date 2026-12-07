"""مولّد تلقائياً — مكتبة zlib_state لـ APL.

مكتبة zlib_state للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zlib_state، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZLIB_STATE_FUNCS = {
    "زليب_حالة_جزيب_حالة_ملف": "zlib_state.GzipStateFile",
    "زليب_حالة_جزيب_حالة_ملف_أساس": "zlib_state.GzipStateFileBase",
    "زليب_حالة_جزيب_حالة_ملف_أساس_أغلق": "zlib_state.GzipStateFileBase.close",
    "زليب_حالة_جزيب_حالة_ملف_أساس_ابحث": "zlib_state.GzipStateFileBase.seek",
    "زليب_حالة_جزيب_حالة_ملف_أساس_اقرأ": "zlib_state.GzipStateFileBase.read",
    "زليب_حالة_جزيب_حالة_ملف_أساس_ترونكات": "zlib_state.GzipStateFileBase.truncate",
    "زليب_حالة_جزيب_حالة_ملف_أساس_ريدابل": "zlib_state.GzipStateFileBase.readable",
    "زليب_حالة_جزيب_حالة_ملف_أساس_ريدينتو": "zlib_state.GzipStateFileBase.readinto",
    "زليب_حالة_جزيب_حالة_ملف_أساس_زسيك": "zlib_state.GzipStateFileBase.zseek",
    "زليب_حالة_جزيب_حالة_ملف_أساس_فيلينو": "zlib_state.GzipStateFileBase.fileno",
    "زليب_حالة_جزيب_حالة_ملف_أساس_يوف": "zlib_state.GzipStateFileBase.eof",
    "زليب_حالة_جزيب_حالة_ملف_أغلق": "zlib_state.GzipStateFile.close",
    "زليب_حالة_جزيب_حالة_ملف_اطّلع": "zlib_state.GzipStateFile.peek",
    "زليب_حالة_جزيب_حالة_ملف_اقرأ": "zlib_state.GzipStateFile.read",
    "زليب_حالة_جزيب_حالة_ملف_اقرأ_1": "zlib_state.GzipStateFile.read1",
    "زليب_حالة_جزيب_حالة_ملف_ديتاتش": "zlib_state.GzipStateFile.detach",
    "زليب_حالة_جزيب_حالة_ملف_ريدلين": "zlib_state.GzipStateFile.readline",
    "زليب_حالة_جزيب_حالة_ملف_ريدينتو": "zlib_state.GzipStateFile.readinto",
    "زليب_حالة_جزيب_حالة_ملف_ريدينتو_1": "zlib_state.GzipStateFile.readinto1",
    "زليب_حالة_جزيب_حالة_ملف_زسيك": "zlib_state.GzipStateFile.zseek",
    "زليب_حالة_جزيب_حالة_ملف_عند_بلوك_باونداري": "zlib_state.GzipStateFile.on_block_boundary",
    "زليب_حالة_جزيب_حالة_ملف_يوف": "zlib_state.GzipStateFile.eof",
}

ZLIB_STATE_CONSTS = {
}

IMPORT_MODULES = ['zlib_state']
IMPORT_CHECK = r"(?<![\w.])(?:zlib_state)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZLIB_STATE_HELP = [
    "# zlib_state - مكتبة zlib_state للغة APL",
]

_ZLIB_STATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zlib_state_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZLIB_STATE_CONSTS:
        return ZLIB_STATE_CONSTS[word]
    if word in ZLIB_STATE_FUNCS:
        return ZLIB_STATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZLIB_STATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZLIB_STATE_TOKEN.sub(_zlib_state_replace, text)
