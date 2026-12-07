"""مولّد تلقائياً — مكتبة mwcli لـ APL.

مكتبة mwcli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mwcli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MWCLI_FUNCS = {
    "موكلي_راوتير_راوتير": "mwcli.router.Router",
    "موكلي_راوتير_راوتير_فورمات_هيلب": "mwcli.router.Router.format_help",
    "موكلي_راوتير_راوتير_فورمات_وتيليتيس": "mwcli.router.Router.format_utilities",
    "موكلي_راوتير_راوتير_فورمات_وساج": "mwcli.router.Router.format_usage",
    "موكلي_راوتير_راوتير_مين": "mwcli.router.Router.main",
    "موكلي_ستريمير_ستريمير": "mwcli.streamer.Streamer",
    "موكلي_ستريمير_ستريمير_اقرأ_جسون": "mwcli.streamer.Streamer.read_json",
    "موكلي_ستريمير_ستريمير_اقرأ_كسمل": "mwcli.streamer.Streamer.read_xml",
    "موكلي_ستريمير_ستريمير_اكتب_جسون": "mwcli.streamer.Streamer.write_json",
    "موكلي_ستريمير_ستريمير_اكتب_سطر": "mwcli.streamer.Streamer.write_line",
    "موكلي_ستريمير_ستريمير_شغّل": "mwcli.streamer.Streamer.run",
    "موكلي_ستريمير_ستريمير_مين": "mwcli.streamer.Streamer.main",
    "موكلي_ستريمير_ستريمير_نو_يكسترا_ارجس": "mwcli.streamer.Streamer.no_extra_args",
    "موكلي_فيليس_ب_7_ز_ريدير": "mwcli.files.p7z.reader",
    "موكلي_فيليس_فونكتيونس_اوتبوت_دير_مسار": "mwcli.files.functions.output_dir_path",
    "موكلي_فيليس_فونكتيونس_ريدير": "mwcli.files.functions.reader",
    "موكلي_فيليس_فونكتيونس_كونكات": "mwcli.files.functions.concat",
    "موكلي_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير": "mwcli.files.functions.ConcatinatingTextReader",
    "موكلي_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_اقرأ": "mwcli.files.functions.ConcatinatingTextReader.read",
    "موكلي_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_ريدلين": "mwcli.files.functions.ConcatinatingTextReader.readline",
    "موكلي_فيليس_فونكتيونس_نورماليز_دير": "mwcli.files.functions.normalize_dir",
    "موكلي_فيليس_فونكتيونس_نورماليز_مسار": "mwcli.files.functions.normalize_path",
    "موكلي_فيليس_فونكتيونس_وريتير": "mwcli.files.functions.writer",
    "موكلي_فيليس_فونكتيونس_يكستراكت_يكستينسيون": "mwcli.files.functions.extract_extension",
    "موكلي_يرورس_ملف_نوع_خطأ": "mwcli.errors.FileTypeError",
}

MWCLI_CONSTS = {
    "موكلي_راوتير_HELP": "mwcli.router.HELP",
    "موكلي_راوتير_USAGE": "mwcli.router.USAGE",
}

IMPORT_MODULES = ['mwcli', 'mwcli.errors', 'mwcli.files.functions', 'mwcli.files.p7z', 'mwcli.router', 'mwcli.streamer']
IMPORT_CHECK = r"(?<![\w.])(?:mwcli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MWCLI_HELP = [
    "# mwcli - مكتبة mwcli للغة APL",
]

_MWCLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mwcli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MWCLI_CONSTS:
        return MWCLI_CONSTS[word]
    if word in MWCLI_FUNCS:
        return MWCLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MWCLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MWCLI_TOKEN.sub(_mwcli_replace, text)
