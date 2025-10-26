import os
from dotenv import load_dotenv

load_dotenv()

# إعدادات البوت
BOT_TOKEN = os.getenv("BOT_TOKEN", "7611875834:AAG_b_-H7_kwPsEL4oUqIfLMM7_x9iEmvJQ")
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
DOWNLOADS_DIR = "downloads"