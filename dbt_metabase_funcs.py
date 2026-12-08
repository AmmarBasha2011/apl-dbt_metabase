"""مولّد تلقائياً — مكتبة dbt_metabase لـ APL.

مكتبة dbtmetabase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbtmetabase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBT_METABASE_FUNCS = {
    "دبتميتاباس_فورمات_ساف_اسم": "dbtmetabase.format.safe_name",
    "دبتميتاباس_فورمات_ساف_ديسكريبتيون": "dbtmetabase.format.safe_description",
    "دبتميتاباس_فورمات_ساف_يدينتيفير": "dbtmetabase.format.safe_identifier",
    "دبتميتاباس_فورمات_سيتوب_تسجيل": "dbtmetabase.format.setup_logging",
    "دبتميتاباس_فورمات_صفّي": "dbtmetabase.format.Filter",
    "دبتميتاباس_فورمات_صفّي_طابق": "dbtmetabase.format.Filter.match",
    "دبتميتاباس_فورمات_فرّغ_يامل": "dbtmetabase.format.dump_yaml",
    "دبتميتاباس_كور_دبت_ميتاباس": "dbtmetabase.core.DbtMetabase",
    "دبتميتاباس_مانيفيست_جمّع": "dbtmetabase.manifest.Group",
    "دبتميتاباس_مانيفيست_جمّع_فروم_فريد_يد": "dbtmetabase.manifest.Group.from_unique_id",
    "دبتميتاباس_مانيفيست_كولومن": "dbtmetabase.manifest.Column",
    "دبتميتاباس_مانيفيست_مانيفيست": "dbtmetabase.manifest.Manifest",
    "دبتميتاباس_مانيفيست_مانيفيست_اقرأ_موديلس": "dbtmetabase.manifest.Manifest.read_models",
    "دبتميتاباس_مانيفيست_موديل": "dbtmetabase.manifest.Model",
    "دبتميتاباس_مانيفيست_موديل_فورمات_ديسكريبتيون": "dbtmetabase.manifest.Model.format_description",
    "دبتميتاباس_ميتاباس_ميتاباس": "dbtmetabase.metabase.Metabase",
    "دبتميتاباس_ميتاباس_ميتاباس_تزامن_داتاباس_ستشيما": "dbtmetabase.metabase.Metabase.sync_database_schema",
    "دبتميتاباس_ميتاباس_ميتاباس_جد_داتاباس": "dbtmetabase.metabase.Metabase.find_database",
    "دبتميتاباس_ميتاباس_ميتاباس_جد_داشبورد": "dbtmetabase.metabase.Metabase.find_dashboard",
    "دبتميتاباس_ميتاباس_ميتاباس_جد_كارد": "dbtmetabase.metabase.Metabase.find_card",
    "دبتميتاباس_ميتاباس_ميتاباس_جد_وسير": "dbtmetabase.metabase.Metabase.find_user",
    "دبتميتاباس_ميتاباس_ميتاباس_جلب_تابليس": "dbtmetabase.metabase.Metabase.get_tables",
    "دبتميتاباس_ميتاباس_ميتاباس_جلب_داتاباس_ميتاداتا": "dbtmetabase.metabase.Metabase.get_database_metadata",
    "دبتميتاباس_ميتاباس_ميتاباس_جلب_داتاباسيس": "dbtmetabase.metabase.Metabase.get_databases",
    "دبتميتاباس_ميتاباس_ميتاباس_جلب_كوليكتيون_عناصر": "dbtmetabase.metabase.Metabase.get_collection_items",
    "دبتميتاباس_ميتاباس_ميتاباس_جلب_كوليكتيونس": "dbtmetabase.metabase.Metabase.get_collections",
    "دبتميتاباس_ميتاباس_ميتاباس_حدّث_تابل": "dbtmetabase.metabase.Metabase.update_table",
    "دبتميتاباس_ميتاباس_ميتاباس_حدّث_تابل_فيلد_وردير": "dbtmetabase.metabase.Metabase.update_table_field_order",
    "دبتميتاباس_ميتاباس_ميتاباس_حدّث_فيلد": "dbtmetabase.metabase.Metabase.update_field",
    "دبتميتاباس_ميتاباس_ميتاباس_فورمات_داشبورد_ورل": "dbtmetabase.metabase.Metabase.format_dashboard_url",
    "دبتميتاباس_ميتاباس_ميتاباس_فورمات_كارد_ورل": "dbtmetabase.metabase.Metabase.format_card_url",
    "دبتميتاباس_يرورس_ارجومينت_خطأ": "dbtmetabase.errors.ArgumentError",
    "دبتميتاباس_يرورس_ميتاباس_حالة_خطأ": "dbtmetabase.errors.MetabaseStateError",
}

DBT_METABASE_CONSTS = {
    "دبتميتاباس_كور_دبت_ميتاباس_افتراضي_HTTP_مهلة": "dbtmetabase.core.DbtMetabase.DEFAULT_HTTP_TIMEOUT",
    "دبتميتاباس_مانيفيست_افتراضي_داتاباس": "dbtmetabase.manifest.DEFAULT_DATABASE",
    "دبتميتاباس_مانيفيست_افتراضي_ستشيما": "dbtmetabase.manifest.DEFAULT_SCHEMA",
}

IMPORT_MODULES = ['dbtmetabase', 'dbtmetabase.core', 'dbtmetabase.errors', 'dbtmetabase.format', 'dbtmetabase.manifest', 'dbtmetabase.metabase']
IMPORT_CHECK = r"(?<![\w.])(?:dbtmetabase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBT_METABASE_HELP = [
    "# dbt_metabase - مكتبة dbtmetabase للغة APL",
]

_DBT_METABASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbt_metabase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBT_METABASE_CONSTS:
        return DBT_METABASE_CONSTS[word]
    if word in DBT_METABASE_FUNCS:
        return DBT_METABASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBT_METABASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBT_METABASE_TOKEN.sub(_dbt_metabase_replace, text)
