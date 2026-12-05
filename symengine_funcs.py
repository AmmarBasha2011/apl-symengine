"""مولّد تلقائياً — مكتبة symengine لـ APL.

مكتبة symengine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية symengine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYMENGINE_FUNCS = {
    "سيمينجين_برينتينج_C_كود_برينتير": "symengine.printing.CCodePrinter",
    "سيمينجين_برينتينج_C_كود_برينتير_دوبرينت": "symengine.printing.CCodePrinter.doprint",
    "سيمينجين_برينتينج_ينيت_برينتينج": "symengine.printing.init_printing",
    "سيمينجين_تيست": "symengine.test",
    "سيمينجين_تيست_وتيليتيس_ريسيس": "symengine.test_utilities.raises",
    "سيمينجين_تيست_وتيليتيس_ريسيس_كونتيكست": "symengine.test_utilities.RaisesContext",
    "سيمينجين_لامبديفي": "symengine.lambdify",
    "سيمينجين_وتيليتيس_سيمبولس": "symengine.utilities.symbols",
    "سيمينجين_وتيليتيس_فار": "symengine.utilities.var",
    "سيمينجين_وتيليتيس_نوت_يتيرابل": "symengine.utilities.NotIterable",
    "سيمينجين_وتيليتيس_هل_تسلسل": "symengine.utilities.is_sequence",
    "سيمينجين_وتيليتيس_يتيرابل": "symengine.utilities.iterable",
}

SYMENGINE_CONSTS = {
    "سيمينجين_تيست_وتيليتيس_USE_بيتيست": "symengine.test_utilities.USE_PYTEST",
}

IMPORT_MODULES = ['symengine', 'symengine.lib.symengine_wrapper', 'symengine.printing', 'symengine.test_utilities', 'symengine.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:symengine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYMENGINE_HELP = [
    "# symengine - مكتبة symengine للغة APL",
]

_SYMENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _symengine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYMENGINE_CONSTS:
        return SYMENGINE_CONSTS[word]
    if word in SYMENGINE_FUNCS:
        return SYMENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYMENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYMENGINE_TOKEN.sub(_symengine_replace, text)
