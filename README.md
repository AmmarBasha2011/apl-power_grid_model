Last updated: 2026-12-05

# مكتبة power_grid_model للغة APL

مكتبة power_grid_model للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `power_grid_model`.

## التثبيت

```
عمار مكتبة تحميل power_grid_model
```

أو من داخل مشروعك:

```apl
استورد power_grid_model
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `power_grid_model`، فلازم تكون متسطبة:

```
pip install power-grid-model
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 50، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوير_جريد_موديل_فاليداتيون_اسيرتيونس_اسيرت_فاليد_باتش_بيانات` | `power_grid_model.validation.assertions.assert_valid_batch_data` | دالة |
| `بوير_جريد_موديل_فاليداتيون_اسيرتيونس_اسيرت_فاليد_ينبوت_بيانات` | `power_grid_model.validation.assertions.assert_valid_input_data` | دالة |
| `بوير_جريد_موديل_فاليداتيون_اسيرتيونس_فاليداتيون_استثناء` | `power_grid_model.validation.assertions.ValidationException` | دالة |
| `بوير_جريد_موديل_فاليداتيون_وتيلس_يرورس_إلى_نص` | `power_grid_model.validation.utils.errors_to_string` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_PQ_سيجما_زوج_خطأ` | `power_grid_model.validation.errors.PQSigmaPairError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ترانسفورمير_كلوك_خطأ` | `power_grid_model.validation.errors.TransformerClockError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_تو_قيم_زيرو_خطأ` | `power_grid_model.validation.errors.TwoValuesZeroError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_سام_قيمة_خطأ` | `power_grid_model.validation.errors.SameValueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_سينجل_فيلد_فاليداتيون_خطأ` | `power_grid_model.validation.errors.SingleFieldValidationError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_فاليداتيون_خطأ` | `power_grid_model.validation.errors.ValidationError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_فاليداتيون_خطأ_جلب_كونتيكست` | `power_grid_model.validation.errors.ValidationError.get_context` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_فاولت_فاس_خطأ` | `power_grid_model.validation.errors.FaultPhaseError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_كومباريسون_خطأ` | `power_grid_model.validation.errors.ComparisonError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_فيلد_فاليداتيون_خطأ` | `power_grid_model.validation.errors.MultiFieldValidationError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_كومبونينت_فاليداتيون_خطأ` | `power_grid_model.validation.errors.MultiComponentValidationError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_مولتي_كومبونينت_نوت_فريد_خطأ` | `power_grid_model.validation.errors.MultiComponentNotUniqueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ميسينج_فولتاج_انجل_ميسوريمينت_خطأ` | `power_grid_model.validation.errors.MissingVoltageAngleMeasurementError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ميسينج_قيمة_خطأ` | `power_grid_model.validation.errors.MissingValueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ميكسيد_بوير_كورينت_سينسور_خطأ` | `power_grid_model.validation.errors.MixedPowerCurrentSensorError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ميكسيد_كورينت_انجل_ميسوريمينت_نوع_خطأ` | `power_grid_model.validation.errors.MixedCurrentAngleMeasurementTypeError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بولين_خطأ` | `power_grid_model.validation.errors.NotBooleanError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بيتوين_خطأ` | `power_grid_model.validation.errors.NotBetweenError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_بيتوين_ور_عند_خطأ` | `power_grid_model.validation.errors.NotBetweenOrAtError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_جريتير_ثان_خطأ` | `power_grid_model.validation.errors.NotGreaterThanError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_جريتير_ور_يكوال_خطأ` | `power_grid_model.validation.errors.NotGreaterOrEqualError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_فريد_خطأ` | `power_grid_model.validation.errors.NotUniqueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_ليس_ثان_خطأ` | `power_grid_model.validation.errors.NotLessThanError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_ليس_ور_يكوال_خطأ` | `power_grid_model.validation.errors.NotLessOrEqualError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_نوت_يدينتيكال_خطأ` | `power_grid_model.validation.errors.NotIdenticalError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ونسوبورتيد_ميسوريد_تيرمينال_نوع` | `power_grid_model.validation.errors.UnsupportedMeasuredTerminalType` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_يد_نوت_ين_داتاسيت_خطأ` | `power_grid_model.validation.errors.IdNotInDatasetError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_اسوسياتيد_ينوم_قيمة_خطأ` | `power_grid_model.validation.errors.InvalidAssociatedEnumValueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_قيمة_خطأ` | `power_grid_model.validation.errors.InvalidValueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_يد_خطأ` | `power_grid_model.validation.errors.InvalidIdError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ينفاليد_ينوم_قيمة_خطأ` | `power_grid_model.validation.errors.InvalidEnumValueError` | دالة |
| `بوير_جريد_موديل_فاليداتيون_يرورس_ينفينيتي_خطأ` | `power_grid_model.validation.errors.InfinityError` | دالة |
| `بوير_جريد_موديل_وتيلس_جسون_ديسيرياليز_فروم_ملف` | `power_grid_model.utils.json_deserialize_from_file` | دالة |
| `بوير_جريد_موديل_وتيلس_جسون_سيرياليز_إلى_ملف` | `power_grid_model.utils.json_serialize_to_file` | دالة |
| `بوير_جريد_موديل_وتيلس_جلب_داتاسيت_باتش_حجم` | `power_grid_model.utils.get_dataset_batch_size` | دالة |
| `بوير_جريد_موديل_وتيلس_جلب_داتاسيت_سيناريو` | `power_grid_model.utils.get_dataset_scenario` | دالة |
| `بوير_جريد_موديل_وتيلس_جلب_كومبونينت_باتش_حجم` | `power_grid_model.utils.get_component_batch_size` | دالة |
| `بوير_جريد_موديل_وتيلس_سيلف_تيست` | `power_grid_model.utils.self_test` | دالة |
| `بوير_جريد_موديل_وتيلس_مسجباك_ديسيرياليز_فروم_تدفق` | `power_grid_model.utils.msgpack_deserialize_from_stream` | دالة |
| `بوير_جريد_موديل_وتيلس_مسجباك_ديسيرياليز_فروم_ملف` | `power_grid_model.utils.msgpack_deserialize_from_file` | دالة |
| `بوير_جريد_موديل_وتيلس_مسجباك_سيرياليز_إلى_تدفق` | `power_grid_model.utils.msgpack_serialize_to_stream` | دالة |
| `بوير_جريد_موديل_وتيلس_مسجباك_سيرياليز_إلى_ملف` | `power_grid_model.utils.msgpack_serialize_to_file` | دالة |
| `بوير_جريد_موديل_وتيلس_يكسبورت_جسون_بيانات` | `power_grid_model.utils.export_json_data` | دالة |
| `بوير_جريد_موديل_وتيلس_يمبورت_جسون_بيانات` | `power_grid_model.utils.import_json_data` | دالة |
| `بوير_جريد_موديل_وتيلس_يمبورت_حدّث_بيانات` | `power_grid_model.utils.import_update_data` | دالة |
| `بوير_جريد_موديل_وتيلس_يمبورت_ينبوت_بيانات` | `power_grid_model.utils.import_input_data` | دالة |
| `بوير_جريد_موديل_وتيلس_ليسينس_TEXT` | `power_grid_model.utils.LICENSE_TEXT` | ثابت |
