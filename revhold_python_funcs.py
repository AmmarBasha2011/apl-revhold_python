"""مولّد تلقائياً — مكتبة revhold_python لـ APL.

مكتبة revhold للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية revhold، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REVHOLD_PYTHON_FUNCS = {
    "ريفهولد_كلينت_ريف_هولد": "revhold.client.RevHold",
    "ريفهولد_كلينت_ريف_هولد_أغلق": "revhold.client.RevHold.close",
    "ريفهولد_كلينت_ريف_هولد_اسك_ي": "revhold.client.RevHold.ask_ai",
    "ريفهولد_كلينت_ريف_هولد_تراك_باتش": "revhold.client.RevHold.track_batch",
    "ريفهولد_كلينت_ريف_هولد_تراك_يفينت": "revhold.client.RevHold.track_event",
    "ريفهولد_كلينت_ريف_هولد_جلب_وساج": "revhold.client.RevHold.get_usage",
    "ريفهولد_يكسيبتيونس_ريف_هولد_خطأ": "revhold.exceptions.RevHoldError",
}

REVHOLD_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['revhold', 'revhold.client', 'revhold.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:revhold)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REVHOLD_PYTHON_HELP = [
    "# revhold_python - مكتبة revhold للغة APL",
]

_REVHOLD_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _revhold_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REVHOLD_PYTHON_CONSTS:
        return REVHOLD_PYTHON_CONSTS[word]
    if word in REVHOLD_PYTHON_FUNCS:
        return REVHOLD_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REVHOLD_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REVHOLD_PYTHON_TOKEN.sub(_revhold_python_replace, text)
