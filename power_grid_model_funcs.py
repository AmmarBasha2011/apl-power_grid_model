"""مولّد تلقائياً — مكتبة power_grid_model لـ APL.

مكتبة power_grid_model للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية power_grid_model، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POWER_GRID_MODEL_FUNCS = {
    "بوير_جريد_موديل_فاليداتيون_اسيرتيونس_اسيرت_فاليد_باتش_بيانات": "power_grid_model.validation.assertions.assert_valid_batch_data",
    "بوير_جريد_موديل_فاليداتيون_اسيرتيونس_اسيرت_فاليد_ينبوت_بيانات": "power_grid_model.validation.assertions.assert_valid_input_data",
    "بوير_جريد_موديل_فاليداتيون_اسيرتيونس_فاليداتيون_استثناء": "power_grid_model.validation.assertions.ValidationException",
    "بوير_جريد_موديل_فاليداتيون_وتيلس_يرورس_إلى_نص": "power_grid_model.validation.utils.errors_to_string",
    "بوير_جريد_موديل_فاليداتيون_يرورس_PQ_سيجما_زوج_خطأ": "power_grid_model.validation.errors.PQSigmaPairError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ترانسفورمير_كلوك_خطأ": "power_grid_model.validation.errors.TransformerClockError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_تو_قيم_زيرو_خطأ": "power_grid_model.validation.errors.TwoValuesZeroError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_سام_قيمة_خطأ": "power_grid_model.validation.errors.SameValueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_سينجل_فيلد_فاليداتيون_خطأ": "power_grid_model.validation.errors.SingleFieldValidationError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_فاليداتيون_خطأ": "power_grid_model.validation.errors.ValidationError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_فاليداتيون_خطأ_جلب_كونتيكست": "power_grid_model.validation.errors.ValidationError.get_context",
    "بوير_جريد_موديل_فاليداتيون_يرورس_فاولت_فاس_خطأ": "power_grid_model.validation.errors.FaultPhaseError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_كومباريسون_خطأ": "power_grid_model.validation.errors.ComparisonError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_فيلد_فاليداتيون_خطأ": "power_grid_model.validation.errors.MultiFieldValidationError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_كومبونينت_فاليداتيون_خطأ": "power_grid_model.validation.errors.MultiComponentValidationError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_كومبونينت_نوت_فريد_خطأ": "power_grid_model.validation.errors.MultiComponentNotUniqueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ميسينج_فولتاج_انجل_ميسوريمينت_خطأ": "power_grid_model.validation.errors.MissingVoltageAngleMeasurementError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ميسينج_قيمة_خطأ": "power_grid_model.validation.errors.MissingValueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ميكسيد_بوير_كورينت_سينسور_خطأ": "power_grid_model.validation.errors.MixedPowerCurrentSensorError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ميكسيد_كورينت_انجل_ميسوريمينت_نوع_خطأ": "power_grid_model.validation.errors.MixedCurrentAngleMeasurementTypeError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بولين_خطأ": "power_grid_model.validation.errors.NotBooleanError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بيتوين_خطأ": "power_grid_model.validation.errors.NotBetweenError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بيتوين_ور_عند_خطأ": "power_grid_model.validation.errors.NotBetweenOrAtError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_جريتير_ثان_خطأ": "power_grid_model.validation.errors.NotGreaterThanError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_جريتير_ور_يكوال_خطأ": "power_grid_model.validation.errors.NotGreaterOrEqualError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_فريد_خطأ": "power_grid_model.validation.errors.NotUniqueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_ليس_ثان_خطأ": "power_grid_model.validation.errors.NotLessThanError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_ليس_ور_يكوال_خطأ": "power_grid_model.validation.errors.NotLessOrEqualError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_نوت_يدينتيكال_خطأ": "power_grid_model.validation.errors.NotIdenticalError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ونسوبورتيد_ميسوريد_تيرمينال_نوع": "power_grid_model.validation.errors.UnsupportedMeasuredTerminalType",
    "بوير_جريد_موديل_فاليداتيون_يرورس_يد_نوت_ين_داتاسيت_خطأ": "power_grid_model.validation.errors.IdNotInDatasetError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_اسوسياتيد_ينوم_قيمة_خطأ": "power_grid_model.validation.errors.InvalidAssociatedEnumValueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_قيمة_خطأ": "power_grid_model.validation.errors.InvalidValueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_يد_خطأ": "power_grid_model.validation.errors.InvalidIdError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_ينوم_قيمة_خطأ": "power_grid_model.validation.errors.InvalidEnumValueError",
    "بوير_جريد_موديل_فاليداتيون_يرورس_ينفينيتي_خطأ": "power_grid_model.validation.errors.InfinityError",
    "بوير_جريد_موديل_وتيلس_جسون_ديسيرياليز_فروم_ملف": "power_grid_model.utils.json_deserialize_from_file",
    "بوير_جريد_موديل_وتيلس_جسون_سيرياليز_إلى_ملف": "power_grid_model.utils.json_serialize_to_file",
    "بوير_جريد_موديل_وتيلس_جلب_داتاسيت_باتش_حجم": "power_grid_model.utils.get_dataset_batch_size",
    "بوير_جريد_موديل_وتيلس_جلب_داتاسيت_سيناريو": "power_grid_model.utils.get_dataset_scenario",
    "بوير_جريد_موديل_وتيلس_جلب_كومبونينت_باتش_حجم": "power_grid_model.utils.get_component_batch_size",
    "بوير_جريد_موديل_وتيلس_سيلف_تيست": "power_grid_model.utils.self_test",
    "بوير_جريد_موديل_وتيلس_مسجباك_ديسيرياليز_فروم_تدفق": "power_grid_model.utils.msgpack_deserialize_from_stream",
    "بوير_جريد_موديل_وتيلس_مسجباك_ديسيرياليز_فروم_ملف": "power_grid_model.utils.msgpack_deserialize_from_file",
    "بوير_جريد_موديل_وتيلس_مسجباك_سيرياليز_إلى_تدفق": "power_grid_model.utils.msgpack_serialize_to_stream",
    "بوير_جريد_موديل_وتيلس_مسجباك_سيرياليز_إلى_ملف": "power_grid_model.utils.msgpack_serialize_to_file",
    "بوير_جريد_موديل_وتيلس_يكسبورت_جسون_بيانات": "power_grid_model.utils.export_json_data",
    "بوير_جريد_موديل_وتيلس_يمبورت_جسون_بيانات": "power_grid_model.utils.import_json_data",
    "بوير_جريد_موديل_وتيلس_يمبورت_حدّث_بيانات": "power_grid_model.utils.import_update_data",
    "بوير_جريد_موديل_وتيلس_يمبورت_ينبوت_بيانات": "power_grid_model.utils.import_input_data",
}

POWER_GRID_MODEL_CONSTS = {
    "بوير_جريد_موديل_وتيلس_ليسينس_TEXT": "power_grid_model.utils.LICENSE_TEXT",
}

IMPORT_MODULES = ['power_grid_model', 'power_grid_model.utils', 'power_grid_model.validation.assertions', 'power_grid_model.validation.errors', 'power_grid_model.validation.utils']
IMPORT_CHECK = r"(?<![\w.])(?:power_grid_model)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POWER_GRID_MODEL_HELP = [
    "# power_grid_model - مكتبة power_grid_model للغة APL",
]

_POWER_GRID_MODEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _power_grid_model_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POWER_GRID_MODEL_CONSTS:
        return POWER_GRID_MODEL_CONSTS[word]
    if word in POWER_GRID_MODEL_FUNCS:
        return POWER_GRID_MODEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POWER_GRID_MODEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POWER_GRID_MODEL_TOKEN.sub(_power_grid_model_replace, text)
