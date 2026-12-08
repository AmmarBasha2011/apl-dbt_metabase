# مكتبة dbt_metabase للغة APL

مكتبة dbtmetabase للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dbtmetabase`.

## التثبيت

```
عمار مكتبة تحميل dbt_metabase
```

أو من داخل مشروعك:

```apl
استورد dbtmetabase
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dbtmetabase`، فلازم تكون متسطبة:

```
pip install dbt-metabase
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 33، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دبتميتاباس_فورمات_ساف_اسم` | `dbtmetabase.format.safe_name` | دالة |
| `دبتميتاباس_فورمات_ساف_ديسكريبتيون` | `dbtmetabase.format.safe_description` | دالة |
| `دبتميتاباس_فورمات_ساف_يدينتيفير` | `dbtmetabase.format.safe_identifier` | دالة |
| `دبتميتاباس_فورمات_سيتوب_تسجيل` | `dbtmetabase.format.setup_logging` | دالة |
| `دبتميتاباس_فورمات_صفّي` | `dbtmetabase.format.Filter` | دالة |
| `دبتميتاباس_فورمات_صفّي_طابق` | `dbtmetabase.format.Filter.match` | دالة |
| `دبتميتاباس_فورمات_فرّغ_يامل` | `dbtmetabase.format.dump_yaml` | دالة |
| `دبتميتاباس_كور_دبت_ميتاباس` | `dbtmetabase.core.DbtMetabase` | دالة |
| `دبتميتاباس_مانيفيست_جمّع` | `dbtmetabase.manifest.Group` | دالة |
| `دبتميتاباس_مانيفيست_جمّع_فروم_فريد_يد` | `dbtmetabase.manifest.Group.from_unique_id` | دالة |
| `دبتميتاباس_مانيفيست_كولومن` | `dbtmetabase.manifest.Column` | دالة |
| `دبتميتاباس_مانيفيست_مانيفيست` | `dbtmetabase.manifest.Manifest` | دالة |
| `دبتميتاباس_مانيفيست_مانيفيست_اقرأ_موديلس` | `dbtmetabase.manifest.Manifest.read_models` | دالة |
| `دبتميتاباس_مانيفيست_موديل` | `dbtmetabase.manifest.Model` | دالة |
| `دبتميتاباس_مانيفيست_موديل_فورمات_ديسكريبتيون` | `dbtmetabase.manifest.Model.format_description` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس` | `dbtmetabase.metabase.Metabase` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_تزامن_داتاباس_ستشيما` | `dbtmetabase.metabase.Metabase.sync_database_schema` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جد_داتاباس` | `dbtmetabase.metabase.Metabase.find_database` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جد_داشبورد` | `dbtmetabase.metabase.Metabase.find_dashboard` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جد_كارد` | `dbtmetabase.metabase.Metabase.find_card` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جد_وسير` | `dbtmetabase.metabase.Metabase.find_user` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جلب_تابليس` | `dbtmetabase.metabase.Metabase.get_tables` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جلب_داتاباس_ميتاداتا` | `dbtmetabase.metabase.Metabase.get_database_metadata` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جلب_داتاباسيس` | `dbtmetabase.metabase.Metabase.get_databases` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جلب_كوليكتيون_عناصر` | `dbtmetabase.metabase.Metabase.get_collection_items` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_جلب_كوليكتيونس` | `dbtmetabase.metabase.Metabase.get_collections` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_حدّث_تابل` | `dbtmetabase.metabase.Metabase.update_table` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_حدّث_تابل_فيلد_وردير` | `dbtmetabase.metabase.Metabase.update_table_field_order` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_حدّث_فيلد` | `dbtmetabase.metabase.Metabase.update_field` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_فورمات_داشبورد_ورل` | `dbtmetabase.metabase.Metabase.format_dashboard_url` | دالة |
| `دبتميتاباس_ميتاباس_ميتاباس_فورمات_كارد_ورل` | `dbtmetabase.metabase.Metabase.format_card_url` | دالة |
| `دبتميتاباس_يرورس_ارجومينت_خطأ` | `dbtmetabase.errors.ArgumentError` | دالة |
| `دبتميتاباس_يرورس_ميتاباس_حالة_خطأ` | `dbtmetabase.errors.MetabaseStateError` | دالة |
| `دبتميتاباس_كور_دبت_ميتاباس_افتراضي_HTTP_مهلة` | `dbtmetabase.core.DbtMetabase.DEFAULT_HTTP_TIMEOUT` | ثابت |
| `دبتميتاباس_مانيفيست_افتراضي_داتاباس` | `dbtmetabase.manifest.DEFAULT_DATABASE` | ثابت |
| `دبتميتاباس_مانيفيست_افتراضي_ستشيما` | `dbtmetabase.manifest.DEFAULT_SCHEMA` | ثابت |
