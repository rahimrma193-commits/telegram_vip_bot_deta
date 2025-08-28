# Telegram VIP Bot (Deta Space Ready)
بوت تيليغرام (Python + Flask + Webhook) + لوحة تحكم HTML/CSS/JS — جاهز للرفع على Deta Space.

## الإعداد السريع
1) ارفع الملف ZIP إلى Deta Space (Create New → Upload).
2) من Settings → Environment Variables أضف:
   - BOT_TOKEN           (مثال: 123456:ABC...)
   - ADMIN_ID            (مثال: 5130562279)
   - VIP_INVITE_LINK     (مثال: https://t.me/+xxxxx)
   - ADMIN_SECRET        (مثال: اختر كلمة سر بسيطة لـ /init)
3) Deploy.
4) بعد نشر التطبيق، احصل على رابط التطبيق (https://your-app-url).
5) افتح في المتصفح:
   https://your-app-url/init?secret=ADMIN_SECRET&base=https://your-app-url
   سيقوم بضبط Webhook تلقائياً.
6) اختبر عبر إرسال /start إلى البوت.

## لوحة التحكم
- /dashboard      : واجهة إدارة تفاعلية
- /api/payments   : بيانات إثباتات الدفع (JSON)
