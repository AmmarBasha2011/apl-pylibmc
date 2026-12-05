"""مولّد تلقائياً — مكتبة pylibmc لـ APL.

مكتبة pylibmc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylibmc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIBMC_FUNCS = {
    "بيليبمك_اقرأ_خطأ": "pylibmc.ReadError",
    "بيليبمك_اكتب_خطأ": "pylibmc.WriteError",
    "بيليبمك_الوكاتيون_خطأ": "pylibmc.AllocationError",
    "بيليبمك_اوتوكونف_نو_اوتوكونف_فاوند": "pylibmc.autoconf.NoAutoconfFound",
    "بيليبمك_اوتوكونف_ونسوبورتيد_اوتوكونف_ميثود": "pylibmc.autoconf.UnsupportedAutoconfMethod",
    "بيليبمك_اوتوكونف_يلاستيكاتش": "pylibmc.autoconf.elasticache",
    "بيليبمك_اوث_بروبليم": "pylibmc.AuthProblem",
    "بيليبمك_اوث_فيلور": "pylibmc.AuthFailure",
    "بيليبمك_باد_مفتاح_بروفيديد": "pylibmc.BadKeyProvided",
    "بيليبمك_بروتوكول_خطأ": "pylibmc.ProtocolError",
    "بيليبمك_بولس_ثريد_مابيد_بول": "pylibmc.pools.ThreadMappedPool",
    "بيليبمك_بولس_ثريد_مابيد_بول_ريسيرف": "pylibmc.pools.ThreadMappedPool.reserve",
    "بيليبمك_بولس_ثريد_مابيد_بول_ريلينكويش": "pylibmc.pools.ThreadMappedPool.relinquish",
    "بيليبمك_بولس_كلينت_بول": "pylibmc.pools.ClientPool",
    "بيليبمك_بولس_كلينت_بول_ريسيرف": "pylibmc.pools.ClientPool.reserve",
    "بيليبمك_بولس_كلينت_بول_فيل": "pylibmc.pools.ClientPool.fill",
    "بيليبمك_بويلد_معلومات": "pylibmc.build_info",
    "بيليبمك_بيانات_دويس_نوت_يكسيست": "pylibmc.DataDoesNotExist",
    "بيليبمك_بيانات_يكسيستس": "pylibmc.DataExists",
    "بيليبمك_تو_بيج": "pylibmc.TooBig",
    "بيليبمك_خطأ": "pylibmc.Error",
    "بيليبمك_خطأ_ريبلي": "pylibmc.ErrorReply",
    "بيليبمك_ذاكرة_مؤقتة_ميس": "pylibmc.CacheMiss",
    "بيليبمك_سوم_يرورس": "pylibmc.SomeErrors",
    "بيليبمك_سيرفير_الوكاتيون_خطأ": "pylibmc.ServerAllocationError",
    "بيليبمك_سيرفير_خطأ": "pylibmc.ServerError",
    "بيليبمك_سيرفير_دون": "pylibmc.ServerDown",
    "بيليبمك_سيرفير_ديد": "pylibmc.ServerDead",
    "بيليبمك_سيستيم_استدعاء_خطأ": "pylibmc.SystemCallError",
    "بيليبمك_فيتش_نوت_فينيشيد": "pylibmc.FetchNotFinished",
    "بيليبمك_فيلور": "pylibmc.Failure",
    "بيليبمك_كلينت_ترانسلات_سيرفير_سبيك": "pylibmc.client.translate_server_spec",
    "بيليبمك_كلينت_ترانسلات_سيرفير_سبيكس": "pylibmc.client.translate_server_specs",
    "بيليبمك_كلينت_خطأ": "pylibmc.ClientError",
    "بيليبمك_كلينت_كلينت": "pylibmc.client.Client",
    "بيليبمك_كلينت_كلينت_جلب_بيهافيورس": "pylibmc.client.Client.get_behaviors",
    "بيليبمك_كلينت_كلينت_ضبط_بيهافيورس": "pylibmc.client.Client.set_behaviors",
    "بيليبمك_كلينت_كلينت_كلون": "pylibmc.client.Client.clone",
    "بيليبمك_كونستس_بيهافيور_قاموس": "pylibmc.consts.BehaviorDict",
    "بيليبمك_كونستس_بيهافيور_قاموس_حدّث": "pylibmc.consts.BehaviorDict.update",
    "بيليبمك_كونستس_وارن_فيريفي_مفاتيح": "pylibmc.consts.warn_verify_keys",
    "بيليبمك_كونيكتيون_بيند_خطأ": "pylibmc.ConnectionBindError",
    "بيليبمك_كونيكتيون_خطأ": "pylibmc.ConnectionError",
    "بيليبمك_مهلة": "pylibmc.Timeout",
    "بيليبمك_نو_سيرفيرس": "pylibmc.NoServers",
    "بيليبمك_نوت_سوبورتيد_خطأ": "pylibmc.NotSupportedError",
    "بيليبمك_نوت_فاوند": "pylibmc.NotFound",
    "بيليبمك_هوست_لوكوب_خطأ": "pylibmc.HostLookupError",
    "بيليبمك_ونكنون_اقرأ_فيلور": "pylibmc.UnknownReadFailure",
    "بيليبمك_ونكنون_حالة_مفتاح": "pylibmc.UnknownStatKey",
    "بيليبمك_ونيكس_سوكيت_خطأ": "pylibmc.UnixSocketError",
    "بيليبمك_ين_بروجريس": "pylibmc.InProgress",
    "بيليبمك_ينفاليد_ارجومينتس": "pylibmc.InvalidArguments",
    "بيليبمك_ينفاليد_هوست_بروتوكول_خطأ": "pylibmc.InvalidHostProtocolError",
}

PYLIBMC_CONSTS = {
}

IMPORT_MODULES = ['pylibmc', 'pylibmc.autoconf', 'pylibmc.client', 'pylibmc.consts', 'pylibmc.pools']
IMPORT_CHECK = r"(?<![\w.])(?:pylibmc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIBMC_HELP = [
    "# pylibmc - مكتبة pylibmc للغة APL",
]

_PYLIBMC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylibmc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIBMC_CONSTS:
        return PYLIBMC_CONSTS[word]
    if word in PYLIBMC_FUNCS:
        return PYLIBMC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIBMC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIBMC_TOKEN.sub(_pylibmc_replace, text)
