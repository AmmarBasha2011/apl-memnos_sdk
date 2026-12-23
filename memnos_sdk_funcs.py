"""مولّد تلقائياً — مكتبة memnos_sdk لـ APL.

مكتبة memnos_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memnos_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMNOS_SDK_FUNCS = {
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت": "memnos_sdk.client.AsyncMemnosClient",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_اكلوس": "memnos_sdk.client.AsyncMemnosClient.aclose",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_ادفيرتيس": "memnos_sdk.client.AsyncMemnosClient.channel_advertise",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_انتظار": "memnos_sdk.client.AsyncMemnosClient.channel_wait",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_بوبليش": "memnos_sdk.client.AsyncMemnosClient.channel_publish",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_بول": "memnos_sdk.client.AsyncMemnosClient.channel_poll",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_سوبسكريب": "memnos_sdk.client.AsyncMemnosClient.channel_subscribe",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_قائمة": "memnos_sdk.client.AsyncMemnosClient.channel_list",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_كلينوب": "memnos_sdk.client.AsyncMemnosClient.channel_cleanup",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_تشانيل_ونسوبسكريب": "memnos_sdk.client.AsyncMemnosClient.channel_unsubscribe",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ريسولف_سيكريت": "memnos_sdk.client.AsyncMemnosClient.resolve_secret",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ريكال": "memnos_sdk.client.AsyncMemnosClient.recall",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ريميمبير": "memnos_sdk.client.AsyncMemnosClient.remember",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_سيسيون_ريجيستير": "memnos_sdk.client.AsyncMemnosClient.session_register",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_سيسيون_قائمة": "memnos_sdk.client.AsyncMemnosClient.session_list",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_سيسيون_هيرتبيت": "memnos_sdk.client.AsyncMemnosClient.session_heartbeat",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_سيسيون_ونريجيستير": "memnos_sdk.client.AsyncMemnosClient.session_unregister",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_فيدباك": "memnos_sdk.client.AsyncMemnosClient.feedback",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_كونتيكست": "memnos_sdk.client.AsyncMemnosClient.context",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_كونسوليدات": "memnos_sdk.client.AsyncMemnosClient.consolidate",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ينبوكس_اكت": "memnos_sdk.client.AsyncMemnosClient.inbox_act",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ينبوكس_ريكال": "memnos_sdk.client.AsyncMemnosClient.inbox_recall",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ينبوكس_سيند": "memnos_sdk.client.AsyncMemnosClient.inbox_send",
    "مكتبة_كلينت_اسينك_ميمنوس_كلينت_ينبوكس_قائمة": "memnos_sdk.client.AsyncMemnosClient.inbox_list",
    "مكتبة_كلينت_ميمنوس_خطأ": "memnos_sdk.client.MemnosError",
    "مكتبة_كلينت_ميمنوس_كلينت": "memnos_sdk.client.MemnosClient",
    "مكتبة_كلينت_ميمنوس_كلينت_أغلق": "memnos_sdk.client.MemnosClient.close",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_ادفيرتيس": "memnos_sdk.client.MemnosClient.channel_advertise",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_انتظار": "memnos_sdk.client.MemnosClient.channel_wait",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_بوبليش": "memnos_sdk.client.MemnosClient.channel_publish",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_بول": "memnos_sdk.client.MemnosClient.channel_poll",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_سوبسكريب": "memnos_sdk.client.MemnosClient.channel_subscribe",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_قائمة": "memnos_sdk.client.MemnosClient.channel_list",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_كلينوب": "memnos_sdk.client.MemnosClient.channel_cleanup",
    "مكتبة_كلينت_ميمنوس_كلينت_تشانيل_ونسوبسكريب": "memnos_sdk.client.MemnosClient.channel_unsubscribe",
    "مكتبة_كلينت_ميمنوس_كلينت_ريسولف_سيكريت": "memnos_sdk.client.MemnosClient.resolve_secret",
    "مكتبة_كلينت_ميمنوس_كلينت_ريكال": "memnos_sdk.client.MemnosClient.recall",
    "مكتبة_كلينت_ميمنوس_كلينت_ريميمبير": "memnos_sdk.client.MemnosClient.remember",
    "مكتبة_كلينت_ميمنوس_كلينت_سيسيون_ريجيستير": "memnos_sdk.client.MemnosClient.session_register",
    "مكتبة_كلينت_ميمنوس_كلينت_سيسيون_قائمة": "memnos_sdk.client.MemnosClient.session_list",
    "مكتبة_كلينت_ميمنوس_كلينت_سيسيون_هيرتبيت": "memnos_sdk.client.MemnosClient.session_heartbeat",
    "مكتبة_كلينت_ميمنوس_كلينت_سيسيون_ونريجيستير": "memnos_sdk.client.MemnosClient.session_unregister",
    "مكتبة_كلينت_ميمنوس_كلينت_فيدباك": "memnos_sdk.client.MemnosClient.feedback",
    "مكتبة_كلينت_ميمنوس_كلينت_كونتيكست": "memnos_sdk.client.MemnosClient.context",
    "مكتبة_كلينت_ميمنوس_كلينت_كونسوليدات": "memnos_sdk.client.MemnosClient.consolidate",
    "مكتبة_كلينت_ميمنوس_كلينت_ميموريس_حسب_نوع": "memnos_sdk.client.MemnosClient.memories_by_type",
    "مكتبة_كلينت_ميمنوس_كلينت_هيلثي": "memnos_sdk.client.MemnosClient.healthy",
    "مكتبة_كلينت_ميمنوس_كلينت_ينبوكس_اكت": "memnos_sdk.client.MemnosClient.inbox_act",
    "مكتبة_كلينت_ميمنوس_كلينت_ينبوكس_ريكال": "memnos_sdk.client.MemnosClient.inbox_recall",
    "مكتبة_كلينت_ميمنوس_كلينت_ينبوكس_سيند": "memnos_sdk.client.MemnosClient.inbox_send",
    "مكتبة_كلينت_ميمنوس_كلينت_ينبوكس_قائمة": "memnos_sdk.client.MemnosClient.inbox_list",
    "مكتبة_كلينت_ميمنوس_كلينت_ينجيست_ملف": "memnos_sdk.client.MemnosClient.ingest_file",
    "مكتبة_ينتيجراتيونس_لامينديكس_ميمنوس_ريتريفير": "memnos_sdk.integrations.llamaindex.MemnosRetriever",
    "مكتبة_ينتيجراتيونس_لامينديكس_ميمنوس_ريتريفير_ساف": "memnos_sdk.integrations.llamaindex.MemnosRetriever.save",
    "مكتبة_ينتيجراتيونس_لانجتشين_ميمنوس_ريتريفير": "memnos_sdk.integrations.langchain.MemnosRetriever",
    "مكتبة_ينتيجراتيونس_لانجتشين_ميمنوس_ريتريفير_ساف": "memnos_sdk.integrations.langchain.MemnosRetriever.save",
    "مكتبة_ينتيجراتيونس_لانجتشين_ميمنوس_ريتريفير_موديل_بوست_ينيت": "memnos_sdk.integrations.langchain.MemnosRetriever.model_post_init",
    "مكتبة_ينتيجراتيونس_لانجراف_ميمنوس_ستور": "memnos_sdk.integrations.langgraph.MemnosStore",
    "مكتبة_ينتيجراتيونس_لانجراف_ميمنوس_ستور_اباتش": "memnos_sdk.integrations.langgraph.MemnosStore.abatch",
    "مكتبة_ينتيجراتيونس_لانجراف_ميمنوس_ستور_باتش": "memnos_sdk.integrations.langgraph.MemnosStore.batch",
    "مكتبة_ينتيجراتيونس_ومنيجينت_كابتور_ريسبونس": "memnos_sdk.integrations.omnigent.capture_response",
}

MEMNOS_SDK_CONSTS = {
    "مكتبة_كلينت_افتراضي_URL": "memnos_sdk.client.DEFAULT_URL",
    "مكتبة_ينتيجراتيونس_ومنيجينت_افتراضي_URL": "memnos_sdk.integrations.omnigent.DEFAULT_URL",
    "مكتبة_ينتيجراتيونس_ومنيجينت_افتراضي_مهلة_S": "memnos_sdk.integrations.omnigent.DEFAULT_TIMEOUT_S",
    "مكتبة_ينتيجراتيونس_ومنيجينت_افتراضي_ناميسباك": "memnos_sdk.integrations.omnigent.DEFAULT_NAMESPACE",
}

IMPORT_MODULES = ['memnos_sdk', 'memnos_sdk.client', 'memnos_sdk.integrations.langchain', 'memnos_sdk.integrations.langgraph', 'memnos_sdk.integrations.llamaindex', 'memnos_sdk.integrations.omnigent']
IMPORT_CHECK = r"(?<![\w.])(?:memnos_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMNOS_SDK_HELP = [
    "# memnos_sdk - مكتبة memnos_sdk للغة APL",
]

_MEMNOS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _memnos_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMNOS_SDK_CONSTS:
        return MEMNOS_SDK_CONSTS[word]
    if word in MEMNOS_SDK_FUNCS:
        return MEMNOS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMNOS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMNOS_SDK_TOKEN.sub(_memnos_sdk_replace, text)
