"""مولّد تلقائياً — مكتبة infobus لـ APL.

مكتبة infobus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية infobus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFOBUS_FUNCS = {
    "ينفوبوس_كلي_جلب_كلينت": "infobus.cli.get_client",
    "ينفوبوس_كلي_مين": "infobus.cli.main",
    "ينفوبوس_كلينت_ينفوبوس_كلينت": "infobus.client.InfobusClient",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_اليرتس": "infobus.client.InfobusClient.get_alerts",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_راوت": "infobus.client.InfobusClient.get_route",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_راوتيس": "infobus.client.InfobusClient.get_routes",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_ريلتيم_بيانات": "infobus.client.InfobusClient.get_realtime_data",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_سكرين": "infobus.client.InfobusClient.get_screen",
    "ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_سكرينس": "infobus.client.InfobusClient.get_screens",
    "ينفوبوس_موديلس_أساس_ينفوبوس_موديل": "infobus.models.BaseInfobusModel",
    "ينفوبوس_موديلس_اليرت": "infobus.models.Alert",
    "ينفوبوس_موديلس_اليرت_فاليدات_سيفيريتي_ليفيل": "infobus.models.Alert.validate_severity_level",
    "ينفوبوس_موديلس_راوت": "infobus.models.Route",
    "ينفوبوس_موديلس_راوت_فاليدات_هيكس_كولور": "infobus.models.Route.validate_hex_color",
    "ينفوبوس_موديلس_ريلتيم_بيانات": "infobus.models.RealtimeData",
    "ينفوبوس_موديلس_سكرين": "infobus.models.Screen",
    "ينفوبوس_موديلس_سكرين_فاليدات_ورينتاتيون": "infobus.models.Screen.validate_orientation",
    "ينفوبوس_موديلس_سيرفيك_ستاتوس": "infobus.models.ServiceStatus",
    "ينفوبوس_موديلس_سيرفيك_ستاتوس_فاليدات_ستاتوس": "infobus.models.ServiceStatus.validate_status",
    "ينفوبوس_موديلس_لوكاتيون": "infobus.models.Location",
    "ينفوبوس_موديلس_لوكاتيون_فاليدات_كورديناتيس": "infobus.models.Location.validate_coordinates",
    "ينفوبوس_موديلس_ويثير": "infobus.models.Weather",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_API_خطأ": "infobus.exceptions.InfobusAPIError",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_اوثينتيكاتيون_خطأ": "infobus.exceptions.InfobusAuthenticationError",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_خطأ": "infobus.exceptions.InfobusError",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_فاليداتيون_خطأ": "infobus.exceptions.InfobusValidationError",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_كونيكتيون_خطأ": "infobus.exceptions.InfobusConnectionError",
    "ينفوبوس_يكسيبتيونس_ينفوبوس_معدل_حد_خطأ": "infobus.exceptions.InfobusRateLimitError",
}

INFOBUS_CONSTS = {
}

IMPORT_MODULES = ['infobus', 'infobus.cli', 'infobus.client', 'infobus.exceptions', 'infobus.models']
IMPORT_CHECK = r"(?<![\w.])(?:infobus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFOBUS_HELP = [
    "# infobus - مكتبة infobus للغة APL",
]

_INFOBUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _infobus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFOBUS_CONSTS:
        return INFOBUS_CONSTS[word]
    if word in INFOBUS_FUNCS:
        return INFOBUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFOBUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFOBUS_TOKEN.sub(_infobus_replace, text)
