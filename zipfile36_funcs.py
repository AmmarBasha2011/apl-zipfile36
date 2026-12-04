"""مولّد تلقائياً — مكتبة zipfile36 لـ APL.

مكتبة zipfile36 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zipfile36، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZIPFILE36_FUNCS = {
    "زيبفيل_36_LZMA_ديكومبريسور": "zipfile36.LZMADecompressor",
    "زيبفيل_36_LZMA_ديكومبريسور_ديكومبريس": "zipfile36.LZMADecompressor.decompress",
    "زيبفيل_36_LZMA_كومبريسور": "zipfile36.LZMACompressor",
    "زيبفيل_36_LZMA_كومبريسور_فلوش": "zipfile36.LZMACompressor.flush",
    "زيبفيل_36_LZMA_كومبريسور_كومبريس": "zipfile36.LZMACompressor.compress",
    "زيبفيل_36_اضمم_معلومات": "zipfile36.ZipInfo",
    "زيبفيل_36_اضمم_معلومات_فروم_ملف": "zipfile36.ZipInfo.from_file",
    "زيبفيل_36_اضمم_معلومات_ملف_هيدير": "zipfile36.ZipInfo.FileHeader",
    "زيبفيل_36_اضمم_معلومات_هل_دير": "zipfile36.ZipInfo.is_dir",
    "زيبفيل_36_اضمم_ملف": "zipfile36.ZipFile",
    "زيبفيل_36_اضمم_ملف_أغلق": "zipfile36.ZipFile.close",
    "زيبفيل_36_اضمم_ملف_افتح": "zipfile36.ZipFile.open",
    "زيبفيل_36_اضمم_ملف_اقرأ": "zipfile36.ZipFile.read",
    "زيبفيل_36_اضمم_ملف_اكتب": "zipfile36.ZipFile.write",
    "زيبفيل_36_اضمم_ملف_برينتدير": "zipfile36.ZipFile.printdir",
    "زيبفيل_36_اضمم_ملف_تيستزيب": "zipfile36.ZipFile.testzip",
    "زيبفيل_36_اضمم_ملف_جيتينفو": "zipfile36.ZipFile.getinfo",
    "زيبفيل_36_اضمم_ملف_سيتباسورد": "zipfile36.ZipFile.setpassword",
    "زيبفيل_36_اضمم_ملف_ناميليست": "zipfile36.ZipFile.namelist",
    "زيبفيل_36_اضمم_ملف_وريتيستر": "zipfile36.ZipFile.writestr",
    "زيبفيل_36_اضمم_ملف_يكستراكت": "zipfile36.ZipFile.extract",
    "زيبفيل_36_اضمم_ملف_يكستراكتال": "zipfile36.ZipFile.extractall",
    "زيبفيل_36_اضمم_ملف_ينفوليست": "zipfile36.ZipFile.infolist",
    "زيبفيل_36_اضمم_يكست_ملف": "zipfile36.ZipExtFile",
    "زيبفيل_36_اضمم_يكست_ملف_أغلق": "zipfile36.ZipExtFile.close",
    "زيبفيل_36_اضمم_يكست_ملف_اطّلع": "zipfile36.ZipExtFile.peek",
    "زيبفيل_36_اضمم_يكست_ملف_اقرأ": "zipfile36.ZipExtFile.read",
    "زيبفيل_36_اضمم_يكست_ملف_اقرأ_1": "zipfile36.ZipExtFile.read1",
    "زيبفيل_36_اضمم_يكست_ملف_ريدابل": "zipfile36.ZipExtFile.readable",
    "زيبفيل_36_اضمم_يكست_ملف_ريدلين": "zipfile36.ZipExtFile.readline",
    "زيبفيل_36_باد_اضمم_ملف": "zipfile36.BadZipFile",
    "زيبفيل_36_بي_اضمم_ملف": "zipfile36.PyZipFile",
    "زيبفيل_36_بي_اضمم_ملف_وريتيبي": "zipfile36.PyZipFile.writepy",
    "زيبفيل_36_لارج_اضمم_ملف": "zipfile36.LargeZipFile",
    "زيبفيل_36_مين": "zipfile36.main",
    "زيبفيل_36_هل_زيبفيل": "zipfile36.is_zipfile",
}

ZIPFILE36_CONSTS = {
    "زيبفيل_36_BZIP2_فيرسيون": "zipfile36.BZIP2_VERSION",
    "زيبفيل_36_LZMA_فيرسيون": "zipfile36.LZMA_VERSION",
    "زيبفيل_36_MAX_يكستراكت_فيرسيون": "zipfile36.MAX_EXTRACT_VERSION",
    "زيبفيل_36_ZIP64_LIMIT": "zipfile36.ZIP64_LIMIT",
    "زيبفيل_36_ZIP64_فيرسيون": "zipfile36.ZIP64_VERSION",
    "زيبفيل_36_ZIP_BZIP2": "zipfile36.ZIP_BZIP2",
    "زيبفيل_36_ZIP_LZMA": "zipfile36.ZIP_LZMA",
    "زيبفيل_36_ZIP_MAX_كومينت": "zipfile36.ZIP_MAX_COMMENT",
    "زيبفيل_36_ZIP_ديفلاتيد": "zipfile36.ZIP_DEFLATED",
    "زيبفيل_36_ZIP_ستوريد": "zipfile36.ZIP_STORED",
    "زيبفيل_36_ZIP_فيليكاونت_LIMIT": "zipfile36.ZIP_FILECOUNT_LIMIT",
    "زيبفيل_36_اضمم_يكست_ملف_MAX_N": "zipfile36.ZipExtFile.MAX_N",
    "زيبفيل_36_اضمم_يكست_ملف_MIN_READ_SIZE": "zipfile36.ZipExtFile.MIN_READ_SIZE",
    "زيبفيل_36_افتراضي_فيرسيون": "zipfile36.DEFAULT_VERSION",
}

IMPORT_MODULES = ['zipfile36']
IMPORT_CHECK = r"(?<![\w.])(?:zipfile36)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZIPFILE36_HELP = [
    "# zipfile36 - مكتبة zipfile36 للغة APL",
]

_ZIPFILE36_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zipfile36_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZIPFILE36_CONSTS:
        return ZIPFILE36_CONSTS[word]
    if word in ZIPFILE36_FUNCS:
        return ZIPFILE36_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZIPFILE36_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZIPFILE36_TOKEN.sub(_zipfile36_replace, text)
