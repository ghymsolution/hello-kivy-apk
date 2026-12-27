[app]

# اسم التطبيق الظاهر على الهاتف
title = Hello Kivy
package.name = hellokivy
package.domain = org.test

# مجلد الكود المصدري
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# إصدار التطبيق
version = 0.1

# المكتبات المطلوبة (زيد أي مكتبة تستعملها هنا)
requirements = python3,kivy

# اتجاه الشاشة
orientation = portrait
fullscreen = 0

# إعدادات أندرويد المستقرة
android.api = 34
android.minapi = 21
android.build_tools_version = 34.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# الصلاحيات (اختياري)
# android.permissions = INTERNET

[buildozer]

# مستوى تفاصيل الـ Log (2 باش تشوف تفاصيل أي خطأ)
log_level = 2

# عدم التوقف عند التحذير من تشغيل Buildozer بصلاحيات root
warn_on_root = 0
