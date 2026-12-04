"""مولّد تلقائياً — مكتبة pyjpegls لـ APL.

مكتبة jpeg_ls للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jpeg_ls، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJPEGLS_FUNCS = {
    "جبيج_لس_بيانات_يو_اقرأ": "jpeg_ls.data_io.read",
    "جبيج_لس_بيانات_يو_اكتب": "jpeg_ls.data_io.write",
    "جبيج_لس_حرف_LS_اقرأ": "jpeg_ls.CharLS.read",
    "جبيج_لس_حرف_LS_اكتب": "jpeg_ls.CharLS.write",
    "جبيج_لس_حرف_LS_جلسريد": "jpeg_ls.CharLS.jlsread",
    "جبيج_لس_حرف_LS_جلسوريت": "jpeg_ls.CharLS.jlswrite",
    "جبيج_لس_حرف_LS_ديكود": "jpeg_ls.CharLS.decode",
    "جبيج_لس_حرف_LS_ديكود_بوفير": "jpeg_ls.CharLS.decode_buffer",
    "جبيج_لس_حرف_LS_ديكود_بيكسيل_بيانات": "jpeg_ls.CharLS.decode_pixel_data",
    "جبيج_لس_حرف_LS_ينكود": "jpeg_ls.CharLS.encode",
    "جبيج_لس_حرف_LS_ينكود_اري": "jpeg_ls.CharLS.encode_array",
    "جبيج_لس_حرف_LS_ينكود_بوفير": "jpeg_ls.CharLS.encode_buffer",
    "جبيج_لس_حرف_LS_ينكود_بيكسيل_بيانات": "jpeg_ls.CharLS.encode_pixel_data",
    "جبيج_لس_ديبوج_لوجير": "jpeg_ls.debug_logger",
}

PYJPEGLS_CONSTS = {
}

IMPORT_MODULES = ['jpeg_ls', 'jpeg_ls.CharLS', 'jpeg_ls.data_io']
IMPORT_CHECK = r"(?<![\w.])(?:jpeg_ls)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJPEGLS_HELP = [
    "# pyjpegls - مكتبة jpeg_ls للغة APL",
]

_PYJPEGLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjpegls_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJPEGLS_CONSTS:
        return PYJPEGLS_CONSTS[word]
    if word in PYJPEGLS_FUNCS:
        return PYJPEGLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJPEGLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJPEGLS_TOKEN.sub(_pyjpegls_replace, text)
