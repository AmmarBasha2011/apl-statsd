"""مولّد تلقائياً — مكتبة statsd لـ APL.

مكتبة statsd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية statsd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STATSD_FUNCS = {
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس": "statsd.client.base.StatsClientBase",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_أغلق": "statsd.client.base.StatsClientBase.close",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_بيبيلين": "statsd.client.base.StatsClientBase.pipeline",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_تيمير": "statsd.client.base.StatsClientBase.timer",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_تيمينج": "statsd.client.base.StatsClientBase.timing",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_جاوج": "statsd.client.base.StatsClientBase.gauge",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ديكر": "statsd.client.base.StatsClientBase.decr",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ضبط": "statsd.client.base.StatsClientBase.set",
    "ستاتسد_كلينت_أساس_إحصاءات_كلينت_أساس_ينكر": "statsd.client.base.StatsClientBase.incr",
    "ستاتسد_كلينت_أساس_بيبيلين_أساس": "statsd.client.base.PipelineBase",
    "ستاتسد_كلينت_أساس_بيبيلين_أساس_بيبيلين": "statsd.client.base.PipelineBase.pipeline",
    "ستاتسد_كلينت_أساس_بيبيلين_أساس_سيند": "statsd.client.base.PipelineBase.send",
    "ستاتسد_كلينت_تدفق_TCP_إحصاءات_كلينت": "statsd.client.stream.TCPStatsClient",
    "ستاتسد_كلينت_تدفق_TCP_إحصاءات_كلينت_كونيكت": "statsd.client.stream.TCPStatsClient.connect",
    "ستاتسد_كلينت_تدفق_تدفق_بيبيلين": "statsd.client.stream.StreamPipeline",
    "ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس": "statsd.client.stream.StreamClientBase",
    "ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_أغلق": "statsd.client.stream.StreamClientBase.close",
    "ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_بيبيلين": "statsd.client.stream.StreamClientBase.pipeline",
    "ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_ريكونيكت": "statsd.client.stream.StreamClientBase.reconnect",
    "ستاتسد_كلينت_تدفق_تدفق_كلينت_أساس_كونيكت": "statsd.client.stream.StreamClientBase.connect",
    "ستاتسد_كلينت_تدفق_ونيكس_سوكيت_إحصاءات_كلينت": "statsd.client.stream.UnixSocketStatsClient",
    "ستاتسد_كلينت_تدفق_ونيكس_سوكيت_إحصاءات_كلينت_كونيكت": "statsd.client.stream.UnixSocketStatsClient.connect",
    "ستاتسد_كلينت_تيمير_تيمير": "statsd.client.timer.Timer",
    "ستاتسد_كلينت_تيمير_تيمير_إيقاف": "statsd.client.timer.Timer.stop",
    "ستاتسد_كلينت_تيمير_تيمير_بدء": "statsd.client.timer.Timer.start",
    "ستاتسد_كلينت_تيمير_تيمير_سيند": "statsd.client.timer.Timer.send",
    "ستاتسد_كلينت_تيمير_ساف_يغلف": "statsd.client.timer.safe_wraps",
    "ستاتسد_كلينت_ودب_إحصاءات_كلينت": "statsd.client.udp.StatsClient",
    "ستاتسد_كلينت_ودب_إحصاءات_كلينت_أغلق": "statsd.client.udp.StatsClient.close",
    "ستاتسد_كلينت_ودب_إحصاءات_كلينت_بيبيلين": "statsd.client.udp.StatsClient.pipeline",
    "ستاتسد_كلينت_ودب_بيبيلين": "statsd.client.udp.Pipeline",
}

STATSD_CONSTS = {
    "ستاتسد_ديفاولتس_HOST": "statsd.defaults.HOST",
    "ستاتسد_ديفاولتس_IPV6": "statsd.defaults.IPV6",
    "ستاتسد_ديفاولتس_PORT": "statsd.defaults.PORT",
    "ستاتسد_ديفاولتس_ماكسودبسيز": "statsd.defaults.MAXUDPSIZE",
}

IMPORT_MODULES = ['statsd', 'statsd.client.base', 'statsd.client.stream', 'statsd.client.timer', 'statsd.client.udp', 'statsd.defaults']
IMPORT_CHECK = r"(?<![\w.])(?:statsd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STATSD_HELP = [
    "# statsd - مكتبة statsd للغة APL",
]

_STATSD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _statsd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STATSD_CONSTS:
        return STATSD_CONSTS[word]
    if word in STATSD_FUNCS:
        return STATSD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STATSD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STATSD_TOKEN.sub(_statsd_replace, text)
