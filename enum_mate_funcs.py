"""مولّد تلقائياً — مكتبة enum_mate لـ APL.

مكتبة enum_mate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enum_mate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENUM_MATE_FUNCS = {
    "ينوم_مات_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "enum_mate.vendor.pytest_cov_helper.temp_cwd",
    "ينوم_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "enum_mate.vendor.pytest_cov_helper.run_cov_test",
    "ينوم_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_ونيت_تيست": "enum_mate.vendor.pytest_cov_helper.run_unit_test",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم": "enum_mate.impl.BetterIntEnum",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم_جلب_حسب_قيمة": "enum_mate.impl.BetterIntEnum.get_by_value",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم_جلب_قيم": "enum_mate.impl.BetterIntEnum.get_values",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم_هل_فاليد_قيمة": "enum_mate.impl.BetterIntEnum.is_valid_value",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم_ينسور_صحيح": "enum_mate.impl.BetterIntEnum.ensure_int",
    "ينوم_مات_يمبل_بيتير_صحيح_ينوم_ينسور_هل_فاليد_قيمة": "enum_mate.impl.BetterIntEnum.ensure_is_valid_value",
    "ينوم_مات_يمبل_بيتير_نص_ينوم": "enum_mate.impl.BetterStrEnum",
    "ينوم_مات_يمبل_بيتير_نص_ينوم_جلب_حسب_قيمة": "enum_mate.impl.BetterStrEnum.get_by_value",
    "ينوم_مات_يمبل_بيتير_نص_ينوم_جلب_قيم": "enum_mate.impl.BetterStrEnum.get_values",
    "ينوم_مات_يمبل_بيتير_نص_ينوم_هل_فاليد_قيمة": "enum_mate.impl.BetterStrEnum.is_valid_value",
    "ينوم_مات_يمبل_بيتير_نص_ينوم_ينسور_نص": "enum_mate.impl.BetterStrEnum.ensure_str",
    "ينوم_مات_يمبل_بيتير_نص_ينوم_ينسور_هل_فاليد_قيمة": "enum_mate.impl.BetterStrEnum.ensure_is_valid_value",
    "ينوم_مات_يمبل_ينوم_ميكسين": "enum_mate.impl.EnumMixin",
    "ينوم_مات_يمبل_ينوم_ميكسين_جلب_حسب_اسم": "enum_mate.impl.EnumMixin.get_by_name",
    "ينوم_مات_يمبل_ينوم_ميكسين_جلب_ناميس": "enum_mate.impl.EnumMixin.get_names",
    "ينوم_مات_يمبل_ينوم_ميكسين_هل_فاليد_اسم": "enum_mate.impl.EnumMixin.is_valid_name",
}

ENUM_MATE_CONSTS = {
    "ينوم_مات_باثس_باكاج_NAME": "enum_mate.paths.PACKAGE_NAME",
}

IMPORT_MODULES = ['enum_mate', 'enum_mate.impl', 'enum_mate.paths', 'enum_mate.vendor.pytest_cov_helper']
IMPORT_CHECK = r"(?<![\w.])(?:enum_mate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENUM_MATE_HELP = [
    "# enum_mate - مكتبة enum_mate للغة APL",
]

_ENUM_MATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _enum_mate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENUM_MATE_CONSTS:
        return ENUM_MATE_CONSTS[word]
    if word in ENUM_MATE_FUNCS:
        return ENUM_MATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENUM_MATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENUM_MATE_TOKEN.sub(_enum_mate_replace, text)
