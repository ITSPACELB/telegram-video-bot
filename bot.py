#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
import os
import asyncio
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
import yt_dlp
from urllib.parse import urlparse

# إعداد التسجيل
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# إعدادات البوت
BOT_TOKEN = os.getenv("BOT_TOKEN", "7611875834:AAG_b_-H7_kwPsEL4oUqIfLMM7_x9iEmvJQ")
DOWNLOADS_DIR = "downloads"
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

# إعدادات yt-dlp المحسّنة
def get_ydl_opts(output_path):
    return {
        'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best',
        'outtmpl': output_path,
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-us,en;q=0.5',
            'Sec-Fetch-Mode': 'navigate',
        },
        'extractor_args': {
            'instagram': {
                'username': None,
                'password': None,
            }
        },
    }

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج أمر /start"""
    welcome_message = (
        "🎬 *مرحباً بك في بوت تحميل الفيديوهات!*\n\n"
        "📌 *المنصات المدعومة:*\n"
        "• Instagram\n"
        "• Facebook\n"
        "• YouTube\n"
        "• TikTok\n"
        "• Twitter/X\n"
        "• وأكثر من 1000+ منصة أخرى\n\n"
        "💡 *كيفية الاستخدام:*\n"
        "فقط أرسل رابط الفيديو وسأقوم بتحميله لك!\n\n"
        "⚠️ *ملاحظة:* يجب أن يكون الفيديو عاماً وليس خاصاً."
    )
    await update.message.reply_text(welcome_message, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج أمر /help"""
    help_text = (
        "❓ *المساعدة*\n\n"
        "📝 *الأوامر المتاحة:*\n"
        "/start - بدء البوت\n"
        "/help - عرض المساعدة\n\n"
        "🔗 *كيفية الاستخدام:*\n"
        "1. انسخ رابط الفيديو من أي منصة\n"
        "2. أرسل الرابط إلى البوت\n"
        "3. انتظر قليلاً حتى يتم التحميل\n"
        "4. استلم الفيديو مباشرة!\n\n"
        "✅ *نصائح:*\n"
        "• تأكد من أن الرابط عام\n"
        "• الفيديوهات الكبيرة قد تستغرق وقتاً أطول\n"
        "• بعض المنصات قد تحتاج لرابط مباشر للفيديو"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

def is_valid_url(url: str) -> bool:
    """التحقق من صحة الرابط"""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج تحميل الفيديو"""
    url = update.message.text.strip()
    chat_id = update.message.chat_id
    message_id = update.message.message_id
    
    # التحقق من صحة الرابط
    if not is_valid_url(url):
        await update.message.reply_text(
            "❌ *خطأ:* الرابط غير صالح!\n"
            "يرجى إرسال رابط يبدأ بـ http أو https",
            parse_mode='Markdown'
        )
        return
    
    # إنشاء مجلد التحميلات
    os.makedirs(DOWNLOADS_DIR, exist_ok=True)
    
    # رسالة الحالة
    status_msg = await update.message.reply_text("⏳ *جاري معالجة الرابط...*", parse_mode='Markdown')
    
    try:
        # إنشاء اسم ملف فريد
        file_path = os.path.join(DOWNLOADS_DIR, f"video_{chat_id}_{message_id}.mp4")
        
        # إعدادات التحميل
        ydl_opts = get_ydl_opts(file_path)
        
        # استخراج معلومات الفيديو
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            await status_msg.edit_text("🔍 *جاري استخراج معلومات الفيديو...*", parse_mode='Markdown')
            info = await asyncio.to_thread(ydl.extract_info, url, download=False)
            
            if not info:
                await status_msg.edit_text("❌ لم أتمكن من العثور على الفيديو. تأكد من أن الرابط صحيح.")
                return
            
            title = info.get('title', 'video')[:100]  # تحديد الطول
            duration = info.get('duration', 0)
            platform = info.get('extractor_key', 'Unknown')
            
            # التحقق من حجم الفيديو
            filesize = info.get('filesize') or info.get('filesize_approx', 0)
            if filesize > MAX_FILE_SIZE:
                await status_msg.edit_text(
                    f"❌ *الفيديو كبير جداً!*\n"
                    f"الحجم: {filesize / (1024*1024):.1f} MB\n"
                    f"الحد الأقصى: {MAX_FILE_SIZE / (1024*1024):.0f} MB",
                    parse_mode='Markdown'
                )
                return
            
            # تحميل الفيديو
            await status_msg.edit_text(f"⬇️ *جاري تحميل الفيديو...*\n📹 {title[:50]}", parse_mode='Markdown')
            await asyncio.to_thread(ydl.download, [url])
        
        # التحقق من وجود الملف
        if not os.path.exists(file_path):
            await status_msg.edit_text("❌ حدث خطأ أثناء حفظ الفيديو. حاول مرة أخرى.")
            return
        
        file_size = os.path.getsize(file_path)
        
        # إرسال الفيديو
        await status_msg.edit_text("📤 *جاري رفع الفيديو...*", parse_mode='Markdown')
        
        with open(file_path, 'rb') as video:
            caption = (
                f"✅ *تم التحميل بنجاح!*\n\n"
                f"📹 *العنوان:* {title}\n"
                f"🎬 *المنصة:* {platform}\n"
                f"📊 *الحجم:* {file_size / (1024*1024):.1f} MB"
            )
            
            if duration:
                caption += f"\n⏱ *المدة:* {duration // 60}:{duration % 60:02d}"
            
            await context.bot.send_video(
                chat_id=chat_id,
                video=video,
                caption=caption,
                parse_mode='Markdown',
                supports_streaming=True,
                read_timeout=60,
                write_timeout=60
            )
        
        # حذف رسالة الحالة
        await status_msg.delete()
        
        # حذف الملف
        os.remove(file_path)
        logger.info(f"تم تحميل فيديو بنجاح: {title} - المستخدم: {chat_id}")
        
    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        logger.error(f"خطأ في التحميل: {error_msg}")
        
        if "Private video" in error_msg or "private" in error_msg.lower():
            await status_msg.edit_text("❌ *هذا الفيديو خاص ولا يمكن تحميله.*\nيجب أن يكون الفيديو عاماً.", parse_mode='Markdown')
        elif "Video unavailable" in error_msg:
            await status_msg.edit_text("❌ *الفيديو غير متاح* أو تم حذفه.", parse_mode='Markdown')
        elif "Login required" in error_msg:
            await status_msg.edit_text("❌ *هذا الفيديو يتطلب تسجيل دخول.*\nلا يمكن تحميل الفيديوهات الخاصة.", parse_mode='Markdown')
        else:
            await status_msg.edit_text(
                "❌ *حدث خطأ أثناء التحميل*\n\n"
                "💡 *الحلول المقترحة:*\n"
                "• تأكد من أن الفيديو عام\n"
                "• جرب رابط مباشر للفيديو\n"
                "• تأكد من أن الرابط صحيح",
                parse_mode='Markdown'
            )
    
    except Exception as e:
        logger.error(f"خطأ غير متوقع: {e}", exc_info=True)
        await status_msg.edit_text(
            "❌ *حدث خطأ غير متوقع*\n"
            "حاول مرة أخرى أو جرب رابطاً آخر.",
            parse_mode='Markdown'
        )
    
    finally:
        # تنظيف الملفات
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالج الأخطاء العام"""
    logger.error(f"Update {update} caused error {context.error}", exc_info=context.error)
    
    if update and update.message:
        try:
            await update.message.reply_text(
                "⚠️ حدث خطأ غير متوقع. حاول مرة أخرى لاحقاً."
            )
        except:
            pass

def main() -> None:
    """تشغيل البوت"""
    logger.info("🚀 بدء تشغيل البوت...")
    
    # إنشاء التطبيق
    application = Application.builder().token(BOT_TOKEN).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))
    
    # معالج الأخطاء
    application.add_error_handler(error_handler)
    
    # تشغيل البوت
    logger.info("✅ البوت يعمل الآن...")
    application.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=True)

if __name__ == "__main__":
    main()