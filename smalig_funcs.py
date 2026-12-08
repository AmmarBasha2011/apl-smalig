"""مولّد تلقائياً — مكتبة smalig لـ APL.

مكتبة smalig للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smalig، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMALIG_FUNCS = {
    "سماليج_وتيلس_جرامار_يامل": "smalig.utils.grammar_yaml",
    "سماليج_وتيلس_كلس": "smalig.utils.cls",
    "سماليج_وتيلس_يامل_ريدير": "smalig.utils.YamlReader",
    "سماليج_وتيلس_يامل_ريدير_اقرأ_يامل": "smalig.utils.YamlReader.read_yaml",
    "سماليج_وتيلس_ينستروكتيون_فيتش": "smalig.utils.InstructionFetch",
    "سماليج_وتيلس_ينستروكتيون_فيتش_ريبلاك": "smalig.utils.InstructionFetch.replace",
    "سماليج_وتيلس_ينستروكتيون_فيتش_فيتش": "smalig.utils.InstructionFetch.fetch",
    "سماليج_وتيلس_ينستروكتيون_فيتش_فيتش_فوزي": "smalig.utils.InstructionFetch.fetch_fuzzy",
    "سماليج_وتيلس_ينستروكتيون_فيتش_فيتش_وبكود": "smalig.utils.InstructionFetch.fetch_opcode",
    "سماليج_وتيلس_ينستروكتيون_فيتش_فيتش_ينست": "smalig.utils.InstructionFetch.fetch_inst",
}

SMALIG_CONSTS = {
}

IMPORT_MODULES = ['smalig', 'smalig.utils']
IMPORT_CHECK = r"(?<![\w.])(?:smalig)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMALIG_HELP = [
    "# smalig - مكتبة smalig للغة APL",
]

_SMALIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smalig_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMALIG_CONSTS:
        return SMALIG_CONSTS[word]
    if word in SMALIG_FUNCS:
        return SMALIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMALIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMALIG_TOKEN.sub(_smalig_replace, text)
