Last updated: 2026-12-04

# مكتبة statsd للغة APL

مكتبة statsd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `statsd`.

## التثبيت

```
عمار مكتبة تحميل statsd
```

أو من داخل مشروعك:

```apl
استورد statsd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `statsd`، فلازم تكون متسطبة:

```
pip install statsd
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 31، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس` | `statsd.client.base.StatsClientBase` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_أغلق` | `statsd.client.base.StatsClientBase.close` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_بيبيلين` | `statsd.client.base.StatsClientBase.pipeline` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_تيمير` | `statsd.client.base.StatsClientBase.timer` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_تيمينج` | `statsd.client.base.StatsClientBase.timing` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_جاوج` | `statsd.client.base.StatsClientBase.gauge` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ديكر` | `statsd.client.base.StatsClientBase.decr` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ضبط` | `statsd.client.base.StatsClientBase.set` | دالة |
| `ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ينكر` | `statsd.client.base.StatsClientBase.incr` | دالة |
| `ستاتسد_كلينت_أساس_بيبيلين_أساس` | `statsd.client.base.PipelineBase` | دالة |
| `ستاتسد_كلينت_أساس_بيبيلين_أساس_بيبيلين` | `statsd.client.base.PipelineBase.pipeline` | دالة |
| `ستاتسد_كلينت_أساس_بيبيلين_أساس_سيند` | `statsd.client.base.PipelineBase.send` | دالة |
| `ستاتسد_كلينت_تدفق_TCP_إحصاءات_كلينت` | `statsd.client.stream.TCPStatsClient` | دالة |
| `ستاتسد_كلينت_تدفق_TCP_إحصاءات_كلينت_كونيكت` | `statsd.client.stream.TCPStatsClient.connect` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_بيبيلين` | `statsd.client.stream.StreamPipeline` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس` | `statsd.client.stream.StreamClientBase` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_أغلق` | `statsd.client.stream.StreamClientBase.close` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_بيبيلين` | `statsd.client.stream.StreamClientBase.pipeline` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_ريكونيكت` | `statsd.client.stream.StreamClientBase.reconnect` | دالة |
| `ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_كونيكت` | `statsd.client.stream.StreamClientBase.connect` | دالة |
| `ستاتسد_كلينت_تدفق_ونيكس_سوكيت_إحصاءات_كلينت` | `statsd.client.stream.UnixSocketStatsClient` | دالة |
| `ستاتسد_كلينت_تدفق_ونيكس_سوكيت_إحصاءات_كلينت_كونيكت` | `statsd.client.stream.UnixSocketStatsClient.connect` | دالة |
| `ستاتسد_كلينت_تيمير_تيمير` | `statsd.client.timer.Timer` | دالة |
| `ستاتسد_كلينت_تيمير_تيمير_إيقاف` | `statsd.client.timer.Timer.stop` | دالة |
| `ستاتسد_كلينت_تيمير_تيمير_بدء` | `statsd.client.timer.Timer.start` | دالة |
| `ستاتسد_كلينت_تيمير_تيمير_سيند` | `statsd.client.timer.Timer.send` | دالة |
| `ستاتسد_كلينت_تيمير_ساف_يغلف` | `statsd.client.timer.safe_wraps` | دالة |
| `ستاتسد_كلينت_ودب_إحصاءات_كلينت` | `statsd.client.udp.StatsClient` | دالة |
| `ستاتسد_كلينت_ودب_إحصاءات_كلينت_أغلق` | `statsd.client.udp.StatsClient.close` | دالة |
| `ستاتسد_كلينت_ودب_إحصاءات_كلينت_بيبيلين` | `statsd.client.udp.StatsClient.pipeline` | دالة |
| `ستاتسد_كلينت_ودب_بيبيلين` | `statsd.client.udp.Pipeline` | دالة |
| `ستاتسد_ديفاولتس_HOST` | `statsd.defaults.HOST` | ثابت |
| `ستاتسد_ديفاولتس_IPV6` | `statsd.defaults.IPV6` | ثابت |
| `ستاتسد_ديفاولتس_PORT` | `statsd.defaults.PORT` | ثابت |
| `ستاتسد_ديفاولتس_ماكسودبسيز` | `statsd.defaults.MAXUDPSIZE` | ثابت |
