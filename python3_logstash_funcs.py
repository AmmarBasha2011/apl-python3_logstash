"""مولّد تلقائياً — مكتبة python3_logstash لـ APL.

مكتبة logstash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logstash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON3_LOGSTASH_FUNCS = {
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس": "logstash.formatter.LogstashFormatterBase",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_جلب_ديبوج_فيلدس": "logstash.formatter.LogstashFormatterBase.get_debug_fields",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_جلب_يكسترا_فيلدس": "logstash.formatter.LogstashFormatterBase.get_extra_fields",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_سيرياليز": "logstash.formatter.LogstashFormatterBase.serialize",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_فورمات_استثناء": "logstash.formatter.LogstashFormatterBase.format_exception",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_فورمات_تيميستامب": "logstash.formatter.LogstashFormatterBase.format_timestamp",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_أساس_فورمات_ساورك": "logstash.formatter.LogstashFormatterBase.format_source",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_فيرسيون_0": "logstash.formatter.LogstashFormatterVersion0",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_فيرسيون_0_فورمات": "logstash.formatter.LogstashFormatterVersion0.format",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_فيرسيون_1": "logstash.formatter.LogstashFormatterVersion1",
    "لوجستاش_فورماتير_لوجستاش_فورماتير_فيرسيون_1_فورمات": "logstash.formatter.LogstashFormatterVersion1.format",
    "لوجستاش_هاندلير_تكب_TCP_لوجستاش_هاندلير": "logstash.handler_tcp.TCPLogstashHandler",
    "لوجستاش_هاندلير_تكب_TCP_لوجستاش_هاندلير_ماك_بيكل": "logstash.handler_tcp.TCPLogstashHandler.makePickle",
    "لوجستاش_هاندلير_ودب_UDP_لوجستاش_هاندلير": "logstash.handler_udp.UDPLogstashHandler",
    "لوجستاش_هاندلير_ودب_UDP_لوجستاش_هاندلير_ماك_بيكل": "logstash.handler_udp.UDPLogstashHandler.makePickle",
}

PYTHON3_LOGSTASH_CONSTS = {
}

IMPORT_MODULES = ['logstash', 'logstash.formatter', 'logstash.handler_tcp', 'logstash.handler_udp']
IMPORT_CHECK = r"(?<![\w.])(?:logstash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON3_LOGSTASH_HELP = [
    "# python3_logstash - مكتبة logstash للغة APL",
]

_PYTHON3_LOGSTASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python3_logstash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON3_LOGSTASH_CONSTS:
        return PYTHON3_LOGSTASH_CONSTS[word]
    if word in PYTHON3_LOGSTASH_FUNCS:
        return PYTHON3_LOGSTASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON3_LOGSTASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON3_LOGSTASH_TOKEN.sub(_python3_logstash_replace, text)
