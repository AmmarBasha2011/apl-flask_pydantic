"""مولّد تلقائياً — مكتبة flask_pydantic لـ APL.

مكتبة flask_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_PYDANTIC_FUNCS = {
    "فلاسك_بيدانتيك_كور_جلب_بودي_قاموس": "flask_pydantic.core.get_body_dict",
    "فلاسك_بيدانتيك_كور_فاليدات": "flask_pydantic.core.validate",
    "فلاسك_بيدانتيك_كور_فاليدات_كثير_موديلس": "flask_pydantic.core.validate_many_models",
    "فلاسك_بيدانتيك_كور_فاليدات_مسار_بارامس": "flask_pydantic.core.validate_path_params",
    "فلاسك_بيدانتيك_كور_ماك_جسون_ريسبونس": "flask_pydantic.core.make_json_response",
    "فلاسك_بيدانتيك_كور_هل_يتيرابل_من_موديلس": "flask_pydantic.core.is_iterable_of_models",
    "فلاسك_بيدانتيك_كور_ونسوبورتيد_ميديا_نوع_ريسبونس": "flask_pydantic.core.unsupported_media_type_response",
    "فلاسك_بيدانتيك_كونفيرتيرس_كونفيرت_كويري_بارامس": "flask_pydantic.converters.convert_query_params",
    "فلاسك_بيدانتيك_يكسيبتيونس_أساس_فلاسك_بيدانتيك_استثناء": "flask_pydantic.exceptions.BaseFlaskPydanticException",
    "فلاسك_بيدانتيك_يكسيبتيونس_جسون_بودي_بارسينج_خطأ": "flask_pydantic.exceptions.JsonBodyParsingError",
    "فلاسك_بيدانتيك_يكسيبتيونس_فاليداتيون_خطأ": "flask_pydantic.exceptions.ValidationError",
    "فلاسك_بيدانتيك_يكسيبتيونس_كثير_موديل_فاليداتيون_خطأ": "flask_pydantic.exceptions.ManyModelValidationError",
    "فلاسك_بيدانتيك_يكسيبتيونس_كثير_موديل_فاليداتيون_خطأ_يرورس": "flask_pydantic.exceptions.ManyModelValidationError.errors",
    "فلاسك_بيدانتيك_يكسيبتيونس_ينفاليد_يتيرابل_من_موديلس_استثناء": "flask_pydantic.exceptions.InvalidIterableOfModelsException",
}

FLASK_PYDANTIC_CONSTS = {
}

IMPORT_MODULES = ['flask_pydantic', 'flask_pydantic.converters', 'flask_pydantic.core', 'flask_pydantic.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:flask_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_PYDANTIC_HELP = [
    "# flask_pydantic - مكتبة flask_pydantic للغة APL",
]

_FLASK_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_PYDANTIC_CONSTS:
        return FLASK_PYDANTIC_CONSTS[word]
    if word in FLASK_PYDANTIC_FUNCS:
        return FLASK_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_PYDANTIC_TOKEN.sub(_flask_pydantic_replace, text)
