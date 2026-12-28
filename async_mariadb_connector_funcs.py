"""مولّد تلقائياً — مكتبة async_mariadb_connector لـ APL.

مكتبة async_mariadb_connector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_mariadb_connector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_MARIADB_CONNECTOR_FUNCS = {
    "مكتبة_إعداد_حمّل_إعداد": "async_mariadb_connector.config.load_config",
    "مكتبة_بولك_بولك_أدرج": "async_mariadb_connector.bulk.bulk_insert",
    "مكتبة_داتافرام_إلى_داتافرام": "async_mariadb_connector.dataframe.to_dataframe",
    "مكتبة_كور_اسينك_ماريا_DB": "async_mariadb_connector.core.AsyncMariaDB",
    "مكتبة_كور_اسينك_ماريا_DB_أغلق": "async_mariadb_connector.core.AsyncMariaDB.close",
    "مكتبة_كور_اسينك_ماريا_DB_جلب_بول_إحصاءات": "async_mariadb_connector.core.AsyncMariaDB.get_pool_stats",
    "مكتبة_كور_اسينك_ماريا_DB_جلب_كونيكتيون": "async_mariadb_connector.core.AsyncMariaDB.get_connection",
    "مكتبة_كور_اسينك_ماريا_DB_ريليس_كونيكتيون": "async_mariadb_connector.core.AsyncMariaDB.release_connection",
    "مكتبة_كور_اسينك_ماريا_DB_فيتش": "async_mariadb_connector.core.AsyncMariaDB.fetch",
    "مكتبة_كور_اسينك_ماريا_DB_فيتش_تدفق": "async_mariadb_connector.core.AsyncMariaDB.fetch_stream",
    "مكتبة_كور_اسينك_ماريا_DB_فيتش_كل": "async_mariadb_connector.core.AsyncMariaDB.fetch_all",
    "مكتبة_كور_اسينك_ماريا_DB_فيتش_كل_دف": "async_mariadb_connector.core.AsyncMariaDB.fetch_all_df",
    "مكتبة_كور_اسينك_ماريا_DB_فيتش_واحد": "async_mariadb_connector.core.AsyncMariaDB.fetch_one",
    "مكتبة_كور_اسينك_ماريا_DB_يكسيكوت": "async_mariadb_connector.core.AsyncMariaDB.execute",
    "مكتبة_كور_اسينك_ماريا_DB_يكسيكوتيماني": "async_mariadb_connector.core.AsyncMariaDB.executemany",
    "مكتبة_يكسيبتيونس_بولك_وبيراتيون_خطأ": "async_mariadb_connector.exceptions.BulkOperationError",
    "مكتبة_يكسيبتيونس_كونيكتيون_خطأ": "async_mariadb_connector.exceptions.ConnectionError",
    "مكتبة_يكسيبتيونس_كويري_خطأ": "async_mariadb_connector.exceptions.QueryError",
    "مكتبة_يكسيبتيونس_ماريا_DB_خطأ": "async_mariadb_connector.exceptions.MariaDBError",
}

ASYNC_MARIADB_CONNECTOR_CONSTS = {
}

IMPORT_MODULES = ['async_mariadb_connector', 'async_mariadb_connector.bulk', 'async_mariadb_connector.config', 'async_mariadb_connector.core', 'async_mariadb_connector.dataframe', 'async_mariadb_connector.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:async_mariadb_connector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_MARIADB_CONNECTOR_HELP = [
    "# async_mariadb_connector - مكتبة async_mariadb_connector للغة APL",
]

_ASYNC_MARIADB_CONNECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_mariadb_connector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_MARIADB_CONNECTOR_CONSTS:
        return ASYNC_MARIADB_CONNECTOR_CONSTS[word]
    if word in ASYNC_MARIADB_CONNECTOR_FUNCS:
        return ASYNC_MARIADB_CONNECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_MARIADB_CONNECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_MARIADB_CONNECTOR_TOKEN.sub(_async_mariadb_connector_replace, text)
