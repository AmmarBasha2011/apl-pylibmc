Last updated: 2026-12-05

# مكتبة pylibmc للغة APL

مكتبة pylibmc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylibmc`.

## التثبيت

```
عمار مكتبة تحميل pylibmc
```

أو من داخل مشروعك:

```apl
استورد pylibmc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylibmc`، فلازم تكون متسطبة:

```
pip install pylibmc
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيليبمك_اقرأ_خطأ` | `pylibmc.ReadError` | دالة |
| `بيليبمك_اكتب_خطأ` | `pylibmc.WriteError` | دالة |
| `بيليبمك_الوكاتيون_خطأ` | `pylibmc.AllocationError` | دالة |
| `بيليبمك_اوتوكونف_نو_اوتوكونف_فاوند` | `pylibmc.autoconf.NoAutoconfFound` | دالة |
| `بيليبمك_اوتوكونف_ونسوبورتيد_اوتوكونف_ميثود` | `pylibmc.autoconf.UnsupportedAutoconfMethod` | دالة |
| `بيليبمك_اوتوكونف_يلاستيكاتش` | `pylibmc.autoconf.elasticache` | دالة |
| `بيليبمك_اوث_بروبليم` | `pylibmc.AuthProblem` | دالة |
| `بيليبمك_اوث_فيلور` | `pylibmc.AuthFailure` | دالة |
| `بيليبمك_باد_مفتاح_بروفيديد` | `pylibmc.BadKeyProvided` | دالة |
| `بيليبمك_بروتوكول_خطأ` | `pylibmc.ProtocolError` | دالة |
| `بيليبمك_بولس_ثريد_مابيد_بول` | `pylibmc.pools.ThreadMappedPool` | دالة |
| `بيليبمك_بولس_ثريد_مابيد_بول_ريسيرف` | `pylibmc.pools.ThreadMappedPool.reserve` | دالة |
| `بيليبمك_بولس_ثريد_مابيد_بول_ريلينكويش` | `pylibmc.pools.ThreadMappedPool.relinquish` | دالة |
| `بيليبمك_بولس_كلينت_بول` | `pylibmc.pools.ClientPool` | دالة |
| `بيليبمك_بولس_كلينت_بول_ريسيرف` | `pylibmc.pools.ClientPool.reserve` | دالة |
| `بيليبمك_بولس_كلينت_بول_فيل` | `pylibmc.pools.ClientPool.fill` | دالة |
| `بيليبمك_بويلد_معلومات` | `pylibmc.build_info` | دالة |
| `بيليبمك_بيانات_دويس_نوت_يكسيست` | `pylibmc.DataDoesNotExist` | دالة |
| `بيليبمك_بيانات_يكسيستس` | `pylibmc.DataExists` | دالة |
| `بيليبمك_تو_بيج` | `pylibmc.TooBig` | دالة |
| `بيليبمك_خطأ` | `pylibmc.Error` | دالة |
| `بيليبمك_خطأ_ريبلي` | `pylibmc.ErrorReply` | دالة |
| `بيليبمك_ذاكرة_مؤقتة_ميس` | `pylibmc.CacheMiss` | دالة |
| `بيليبمك_سوم_يرورس` | `pylibmc.SomeErrors` | دالة |
| `بيليبمك_سيرفير_الوكاتيون_خطأ` | `pylibmc.ServerAllocationError` | دالة |
| `بيليبمك_سيرفير_خطأ` | `pylibmc.ServerError` | دالة |
| `بيليبمك_سيرفير_دون` | `pylibmc.ServerDown` | دالة |
| `بيليبمك_سيرفير_ديد` | `pylibmc.ServerDead` | دالة |
| `بيليبمك_سيستيم_استدعاء_خطأ` | `pylibmc.SystemCallError` | دالة |
| `بيليبمك_فيتش_نوت_فينيشيد` | `pylibmc.FetchNotFinished` | دالة |
| `بيليبمك_فيلور` | `pylibmc.Failure` | دالة |
| `بيليبمك_كلينت_ترانسلات_سيرفير_سبيك` | `pylibmc.client.translate_server_spec` | دالة |
| `بيليبمك_كلينت_ترانسلات_سيرفير_سبيكس` | `pylibmc.client.translate_server_specs` | دالة |
| `بيليبمك_كلينت_خطأ` | `pylibmc.ClientError` | دالة |
| `بيليبمك_كلينت_كلينت` | `pylibmc.client.Client` | دالة |
| `بيليبمك_كلينت_كلينت_جلب_بيهافيورس` | `pylibmc.client.Client.get_behaviors` | دالة |
| `بيليبمك_كلينت_كلينت_ضبط_بيهافيورس` | `pylibmc.client.Client.set_behaviors` | دالة |
| `بيليبمك_كلينت_كلينت_كلون` | `pylibmc.client.Client.clone` | دالة |
| `بيليبمك_كونستس_بيهافيور_قاموس` | `pylibmc.consts.BehaviorDict` | دالة |
| `بيليبمك_كونستس_بيهافيور_قاموس_حدّث` | `pylibmc.consts.BehaviorDict.update` | دالة |
| `بيليبمك_كونستس_وارن_فيريفي_مفاتيح` | `pylibmc.consts.warn_verify_keys` | دالة |
| `بيليبمك_كونيكتيون_بيند_خطأ` | `pylibmc.ConnectionBindError` | دالة |
| `بيليبمك_كونيكتيون_خطأ` | `pylibmc.ConnectionError` | دالة |
| `بيليبمك_مهلة` | `pylibmc.Timeout` | دالة |
| `بيليبمك_نو_سيرفيرس` | `pylibmc.NoServers` | دالة |
| `بيليبمك_نوت_سوبورتيد_خطأ` | `pylibmc.NotSupportedError` | دالة |
| `بيليبمك_نوت_فاوند` | `pylibmc.NotFound` | دالة |
| `بيليبمك_هوست_لوكوب_خطأ` | `pylibmc.HostLookupError` | دالة |
| `بيليبمك_ونكنون_اقرأ_فيلور` | `pylibmc.UnknownReadFailure` | دالة |
| `بيليبمك_ونكنون_حالة_مفتاح` | `pylibmc.UnknownStatKey` | دالة |
| `بيليبمك_ونيكس_سوكيت_خطأ` | `pylibmc.UnixSocketError` | دالة |
| `بيليبمك_ين_بروجريس` | `pylibmc.InProgress` | دالة |
| `بيليبمك_ينفاليد_ارجومينتس` | `pylibmc.InvalidArguments` | دالة |
| `بيليبمك_ينفاليد_هوست_بروتوكول_خطأ` | `pylibmc.InvalidHostProtocolError` | دالة |
