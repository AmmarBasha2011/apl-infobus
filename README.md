# مكتبة infobus للغة APL

مكتبة infobus للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `infobus`.

## التثبيت

```
عمار مكتبة تحميل infobus
```

أو من داخل مشروعك:

```apl
استورد infobus
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `infobus`، فلازم تكون متسطبة:

```
pip install infobus
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفوبوس_كلي_جلب_كلينت` | `infobus.cli.get_client` | دالة |
| `ينفوبوس_كلي_مين` | `infobus.cli.main` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت` | `infobus.client.InfobusClient` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_اليرتس` | `infobus.client.InfobusClient.get_alerts` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_راوت` | `infobus.client.InfobusClient.get_route` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_راوتيس` | `infobus.client.InfobusClient.get_routes` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_ريلتيم_بيانات` | `infobus.client.InfobusClient.get_realtime_data` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_سكرين` | `infobus.client.InfobusClient.get_screen` | دالة |
| `ينفوبوس_كلينت_ينفوبوس_كلينت_جلب_سكرينس` | `infobus.client.InfobusClient.get_screens` | دالة |
| `ينفوبوس_موديلس_أساس_ينفوبوس_موديل` | `infobus.models.BaseInfobusModel` | دالة |
| `ينفوبوس_موديلس_اليرت` | `infobus.models.Alert` | دالة |
| `ينفوبوس_موديلس_اليرت_فاليدات_سيفيريتي_ليفيل` | `infobus.models.Alert.validate_severity_level` | دالة |
| `ينفوبوس_موديلس_راوت` | `infobus.models.Route` | دالة |
| `ينفوبوس_موديلس_راوت_فاليدات_هيكس_كولور` | `infobus.models.Route.validate_hex_color` | دالة |
| `ينفوبوس_موديلس_ريلتيم_بيانات` | `infobus.models.RealtimeData` | دالة |
| `ينفوبوس_موديلس_سكرين` | `infobus.models.Screen` | دالة |
| `ينفوبوس_موديلس_سكرين_فاليدات_ورينتاتيون` | `infobus.models.Screen.validate_orientation` | دالة |
| `ينفوبوس_موديلس_سيرفيك_ستاتوس` | `infobus.models.ServiceStatus` | دالة |
| `ينفوبوس_موديلس_سيرفيك_ستاتوس_فاليدات_ستاتوس` | `infobus.models.ServiceStatus.validate_status` | دالة |
| `ينفوبوس_موديلس_لوكاتيون` | `infobus.models.Location` | دالة |
| `ينفوبوس_موديلس_لوكاتيون_فاليدات_كورديناتيس` | `infobus.models.Location.validate_coordinates` | دالة |
| `ينفوبوس_موديلس_ويثير` | `infobus.models.Weather` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_API_خطأ` | `infobus.exceptions.InfobusAPIError` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_اوثينتيكاتيون_خطأ` | `infobus.exceptions.InfobusAuthenticationError` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_خطأ` | `infobus.exceptions.InfobusError` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_فاليداتيون_خطأ` | `infobus.exceptions.InfobusValidationError` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_كونيكتيون_خطأ` | `infobus.exceptions.InfobusConnectionError` | دالة |
| `ينفوبوس_يكسيبتيونس_ينفوبوس_معدل_حد_خطأ` | `infobus.exceptions.InfobusRateLimitError` | دالة |
