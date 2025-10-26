# 🎬 Telegram Video Downloader Bot

بوت تليغرام احترافي لتحميل الفيديوهات من Instagram, Facebook, YouTube, TikTok وأكثر من 1000+ منصة.

## ✨ المميزات

- ✅ دعم Instagram (ريلز، قصص، فيديوهات)
- ✅ دعم Facebook
- ✅ دعم YouTube
- ✅ دعم TikTok
- ✅ دعم Twitter/X
- ✅ واجهة عربية سهلة وبسيطة
- ✅ معالجة احترافية للأخطاء
- ✅ رسائل حالة تفاعلية
- ✅ تنظيف تلقائي للملفات

## 🤖 معلومات البوت

- **اسم المستخدم:** @Hdownloads_bot
- **المنصات المدعومة:** أكثر من 1000 منصة
- **الحد الأقصى لحجم الملف:** 50 MB

## 🚀 التثبيت على السيرفر (Contabo)

### 1. تثبيت المتطلبات الأساسية

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv git ffmpeg
```

### 2. استنساخ المشروع

```bash
cd ~
mkdir -p projects
cd projects
git clone https://github.com/Hdownloads_bot/telegram-video-bot.git
cd telegram-video-bot
```

### 3. إنشاء البيئة الافتراضية

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. تثبيت المتطلبات

```bash
pip install -r requirements.txt
```

### 5. إعداد ملف البيئة

```bash
nano .env
```

أضف المحتوى التالي:
```
BOT_TOKEN=your_bot_token_here
MAX_FILE_SIZE=52428800
DOWNLOADS_DIR=downloads
```

احفظ بالضغط على `Ctrl+O` ثم `Enter` ثم `Ctrl+X`

### 6. تشغيل البوت (اختبار)

```bash
python3 bot.py
```

## 🔄 التشغيل التلقائي مع systemd

### إنشاء ملف الخدمة

```bash
sudo nano /etc/systemd/system/telegram-video-bot.service
```

### محتوى ملف الخدمة

```ini
[Unit]
Description=Telegram Video Downloader Bot
After=network.target

[Service]
Type=simple
User=YOUR_USERNAME
WorkingDirectory=/home/YOUR_USERNAME/projects/telegram-video-bot
Environment="PATH=/home/YOUR_USERNAME/projects/telegram-video-bot/venv/bin"
ExecStart=/home/YOUR_USERNAME/projects/telegram-video-bot/venv/bin/python3 bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

⚠️ **استبدل `YOUR_USERNAME` باسم المستخدم الفعلي على السيرفر**

### تفعيل وتشغيل الخدمة

```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-video-bot
sudo systemctl start telegram-video-bot
```

### أوامر التحكم بالخدمة

```bash
# عرض حالة البوت
sudo systemctl status telegram-video-bot

# إيقاف البوت
sudo systemctl stop telegram-video-bot

# إعادة تشغيل البوت
sudo systemctl restart telegram-video-bot

# عرض سجلات البوت (مباشر)
sudo journalctl -u telegram-video-bot -f

# عرض آخر 50 سطر من السجلات
sudo journalctl -u telegram-video-bot -n 50
```

## 🔄 تحديث المشروع

عندما تقوم بتحديث الكود على GitHub:

```bash
cd ~/projects/telegram-video-bot
git pull
source venv/bin/activate
pip install -r requirements.txt --upgrade
sudo systemctl restart telegram-video-bot
```

## 📝 استخدام البوت

1. ابحث عن البوت: [@Hdownloads_bot](https://t.me/Hdownloads_bot)
2. اضغط على `/start`
3. أرسل رابط الفيديو
4. انتظر قليلاً... سيصلك الفيديو! 🎉

## 🛠️ المتطلبات التقنية

- Python 3.8+
- python-telegram-bot 20.7
- yt-dlp (أحدث إصدار)
- ffmpeg (لدمج الصوت والفيديو)

## 📂 هيكل المشروع

```
telegram-video-bot/
├── bot.py              # الملف الرئيسي للبوت
├── config.py           # ملف الإعدادات
├── requirements.txt    # المتطلبات
├── .env               # المتغيرات البيئية (لا يُرفع على GitHub)
├── .gitignore         # ملفات مستبعدة من Git
├── README.md          # هذا الملف
├── downloads/         # مجلد التحميلات المؤقت
└── bot.log           # ملف السجلات
```

## 🐛 حل المشاكل الشائعة

### البوت لا يرد

```bash
# تحقق من حالة الخدمة
sudo systemctl status telegram-video-bot

# تحقق من السجلات
sudo journalctl -u telegram-video-bot -n 100
```

### خطأ في التوكن

تأكد من أن ملف `.env` يحتوي على التوكن الصحيح

### خطأ في تحميل الفيديو

- تأكد من أن `ffmpeg` مثبت
- تأكد من أن الرابط عام وليس خاص
- بعض المنصات قد تحظر التحميل الآلي

## 🔒 الأمان

- لا تشارك ملف `.env` أبداً
- لا ترفع التوكن على GitHub
- احتفظ بنسخة احتياطية من التوكن في مكان آمن

## 📧 التواصل

للإبلاغ عن المشاكل أو الاقتراحات، افتح Issue على GitHub

## 📄 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام الشخصي والتعليمي.

---

**صُنع بـ ❤️ لمجتمع التليغرام العربي**