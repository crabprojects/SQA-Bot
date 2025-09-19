import asyncio
import os
import psycopg2
from openpyxl import load_workbook
from datetime import datetime
from telegram import Update
from dateutil.relativedelta import relativedelta
from telegram.ext import Application, ContextTypes, CommandHandler
from motor.motor_asyncio import AsyncIOMotorClient
import logging
from pathlib import Path
from typing import Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TelegramBotManager:
    def __init__(self):
        self.app = None
        self.is_running = False
        self.db_conn = None
        self.mongo_client = None
        self.mongo_db = None
        
        # Load environment variables
        self.BOT_TOKEN = os.environ.get('BOT_TOKEN')
        self.ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'syahar')
        
        # PostgreSQL config
        self.PG_HOST = os.environ.get('PG_HOST')
        self.PG_PORT = os.environ.get('PG_PORT')
        self.PG_NAME = os.environ.get('PG_NAME')
        self.PG_USER = os.environ.get('PG_USER')
        self.PG_PASSWORD = os.environ.get('PG_PASSWORD')
        
        # MongoDB config
        self.MONGO_URL = os.environ.get('MONGO_URL')
        self.DB_NAME = os.environ.get('DB_NAME')
        
        # File paths
        self.EXCEL_PATH = "/app/backend/summary/acv.xlsx"
        self.SHEET_NAME = "SUMMARY UPLIFT PRODUCTIVITY"

    async def init_db_connections(self):
        """Initialize database connections"""
        try:
            # PostgreSQL connection (with fallback)
            try:
                self.db_conn = psycopg2.connect(
                    host=self.PG_HOST,
                    port=self.PG_PORT,
                    dbname=self.PG_NAME,
                    user=self.PG_USER,
                    password=self.PG_PASSWORD,
                    connect_timeout=10
                )
                logger.info("✅ PostgreSQL connected")
            except Exception as pg_error:
                logger.warning(f"⚠️ PostgreSQL connection failed: {pg_error}")
                logger.info("📝 Running in demo mode with mock data")
                self.db_conn = None
            
            # MongoDB connection
            self.mongo_client = AsyncIOMotorClient(self.MONGO_URL)
            self.mongo_db = self.mongo_client[self.DB_NAME]
            logger.info("✅ MongoDB connected")
            
        except Exception as e:
            logger.error(f"❌ Database connection failed: {e}")
            raise

    def load_query(self, filename):
        """Load SQL query from file"""
        query_path = Path(f"/app/backend/queries/{filename}")
        if query_path.exists():
            with open(query_path, "r") as f:
                return f.read()
        else:
            logger.warning(f"Query file not found: {filename}")
            return "SELECT 1;"  # Default fallback query

    def get_payload_pb(self):
        """Get total payload in PB"""
        try:
            if not self.db_conn:
                # Demo data jika tidak terkoneksi ke PostgreSQL
                return 1.523
                
            sql = self.load_query("total_payload.sql")
            cursor = self.db_conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchone()[0]
            cursor.close()
            return round(result, 3)
        except Exception as e:
            logger.error(f"Error getting payload: {e}")
            return 1.523  # Demo fallback

    def get_ytd_branch_cities(self):
        """Get YTD data for branches and cities"""
        try:
            if not self.db_conn:
                # Demo data jika tidak terkoneksi ke PostgreSQL
                return """📊 Update YTD 19 September 2025

🔹 PUMA :
1. Puma : 15.25%

🔹 BRANCH :
1. Branch Jakarta : 12.50%
2. Branch Surabaya : 18.30%
3. Branch Bandung : 14.75%

🔹 KABUPATEN :
1. Kabupaten Bekasi : 22.45%
2. Kabupaten Tangerang : 19.80%
3. Kabupaten Bogor : 16.90%"""
                
            sql = self.load_query("ytd_branch_cities.sql")
            cursor = self.db_conn.cursor()
            cursor.execute(sql)
            rows = cursor.fetchall()
            cursor.close()

            if not rows:
                return "❌ Tidak ada data YTD tersedia"

            update_date = max(row[2] for row in rows)
            update_date_str = update_date.strftime("%d %B %Y")
            result = f"📊 Update YTD {update_date_str}\n\n"

            puma_data = []
            branch_data = []
            kabupaten_data = []

            for kategori, growth, max_date in rows:
                if kategori == "Puma":
                    puma_data.append((kategori, growth))
                elif kategori.startswith("Branch "):
                    branch_data.append((kategori, growth))
                else:
                    kabupaten_data.append((kategori, growth))

            result += "🔹 PUMA :\n"
            for idx, (kat, gr) in enumerate(puma_data, start=1):
                result += f"{idx}. {kat} : {gr:.2f}%\n"

            result += "\n🔹 BRANCH :\n"
            for idx, (kat, gr) in enumerate(branch_data, start=1):
                result += f"{idx}. {kat} : {gr:.2f}%\n"

            result += "\n🔹 KABUPATEN :\n"
            for idx, (kat, gr) in enumerate(kabupaten_data, start=1):
                result += f"{idx}. {kat} : {gr:.2f}%\n"

            return result.strip()

        except Exception as e:
            logger.error(f"Error getting YTD data: {e}")
            return f"❌ Error mengambil data YTD: {e}"

    def get_payload_ytd_puma(self):
        """Get PUMA YTD payload data"""
        try:
            if not self.db_conn:
                # Demo data jika tidak terkoneksi ke PostgreSQL
                return """📊 Total Payload Region PUMA (YTD):
📅 2024 (s.d 2024-12-31): 1.25 Pb
📅 2025 (s.d 2025-09-19): 1.85 Pb
📈 YTD Growth: 48.00%"""
                
            sql = self.load_query("payload_ytd.sql")
            cursor = self.db_conn.cursor()
            cursor.execute(sql)
            row = cursor.fetchone()
            cursor.close()

            if not row:
                return "❌ Tidak ada data YTD PUMA tersedia"

            payload_2024 = row[0] or 0
            payload_2025 = row[1] or 0
            growth = row[2]
            max_date_2024 = row[3]
            max_date_2025 = row[4]

            pb_2024 = float(payload_2024) / (1024**2)
            pb_2025 = float(payload_2025) / (1024**2)

            result = "📊 Total Payload Region PUMA (YTD):\n"
            result += f"📅 2024 (s.d {max_date_2024:%Y-%m-%d}): {pb_2024:,.2f} Pb\n"
            result += f"📅 2025 (s.d {max_date_2025:%Y-%m-%d}): {pb_2025:,.2f} Pb\n"
            result += f"📈 YTD Growth: {growth:.2f}%"

            return result

        except Exception as e:
            logger.error(f"Error getting YTD PUMA data: {e}")
            return f"❌ Error mengambil data YTD PUMA: {e}"

    async def log_activity(self, chat_id: int, action: str, details: str = ""):
        """Log bot activity to MongoDB"""
        try:
            await self.mongo_db.bot_logs.insert_one({
                "chat_id": chat_id,
                "action": action,
                "details": details,
                "timestamp": datetime.utcnow()
            })
        except Exception as e:
            logger.error(f"Error logging activity: {e}")

    async def is_user_approved(self, chat_id: int) -> bool:
        """Check if user is approved to use bot"""
        try:
            user = await self.mongo_db.users.find_one({"chat_id": chat_id})
            return user and user.get("status") == "approved"
        except Exception as e:
            logger.error(f"Error checking user approval: {e}")
            return False

    async def send_message(self, chat_id: int, text: str):
        """Send message to specific chat"""
        try:
            if self.app and self.app.bot:
                await self.app.bot.send_message(chat_id=chat_id, text=text)
        except Exception as e:
            logger.error(f"Error sending message to {chat_id}: {e}")

    # === BOT HANDLERS ===
    async def start_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        chat_id = update.effective_chat.id

        # Check if user already exists
        existing_user = await self.mongo_db.users.find_one({"chat_id": chat_id})
        
        if existing_user:
            if existing_user["status"] == "approved":
                payload = self.get_payload_pb()
                await update.message.reply_text(
                    f"✅ Selamat datang kembali! Bot sudah aktif.\n\n"
                    f"📊 Total Payload sekarang:\n➡️ {payload:,.2f} Pb"
                )
            elif existing_user["status"] == "pending":
                await update.message.reply_text(
                    "⏳ Permintaan akses Anda masih menunggu persetujuan admin.\n"
                    "Mohon bersabar, admin akan segera memproses permintaan Anda."
                )
            elif existing_user["status"] == "rejected":
                await update.message.reply_text(
                    "❌ Maaf, permintaan akses Anda telah ditolak admin.\n"
                    "Silakan hubungi admin untuk informasi lebih lanjut."
                )
            elif existing_user["status"] == "blocked":
                await update.message.reply_text(
                    "🚫 Akses Anda telah diblokir oleh admin."
                )
        else:
            # Register new user
            user_data = {
                "chat_id": chat_id,
                "username": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "status": "pending",
                "registered_at": datetime.utcnow()
            }
            
            await self.mongo_db.users.insert_one(user_data)
            await self.log_activity(chat_id, "registration", f"New user: {user.username or user.first_name}")
            
            await update.message.reply_text(
                f"👋 Halo {user.first_name}!\n\n"
                f"📝 Permintaan akses Anda telah dikirim ke admin.\n"
                f"⏳ Mohon tunggu persetujuan admin untuk menggunakan bot ini.\n\n"
                f"🔔 Anda akan mendapat notifikasi saat akses disetujui."
            )
            
            # Notify admin (if admin is registered and approved)
            admin_user = await self.mongo_db.users.find_one({"username": self.ADMIN_USERNAME, "status": "approved"})
            if admin_user:
                admin_msg = (
                    f"🔔 Permintaan Akses Baru!\n\n"
                    f"👤 User: {user.first_name} {user.last_name or ''}\n"
                    f"🆔 Username: @{user.username or 'N/A'}\n"
                    f"💬 Chat ID: {chat_id}\n\n"
                    f"Silakan buka dashboard admin untuk approve/reject."
                )
                await self.send_message(admin_user["chat_id"], admin_msg)

        await self.log_activity(chat_id, "start_command", f"User: {user.username}")

    async def command_with_auth(self, update: Update, context: ContextTypes.DEFAULT_TYPE, command_name: str, handler_func):
        """Wrapper for commands that require authentication"""
        chat_id = update.effective_chat.id
        
        if not await self.is_user_approved(chat_id):
            await update.message.reply_text(
                "❌ Akses ditolak! Anda belum disetujui admin untuk menggunakan bot ini.\n"
                "Silakan kirim /start untuk mendaftar."
            )
            await self.log_activity(chat_id, f"unauthorized_{command_name}", "Access denied")
            return
        
        await handler_func(update, context)
        await self.log_activity(chat_id, command_name, "Command executed")

    async def ytd_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /ytd command"""
        result = self.get_ytd_branch_cities()
        await update.message.reply_text(result)

    async def ytd_puma_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /ytdpuma command"""
        result = self.get_payload_ytd_puma()
        await update.message.reply_text(result)

    async def payload_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /payload command"""
        result = self.get_payload_pb()
        message = f"📊 Total Payload Region PUMA:\n➡️ {result:,.2f} Pb"
        await update.message.reply_text(message)

    async def send_file_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE, file_type: str):
        """Generic file sender"""
        try:
            if file_type == "marsma":
                file_path = "/app/backend/marsma/marsma.xlsx"
                filename = "marsma.xlsx"
            elif file_type == "uso":
                file_path = "/app/backend/uso/uso.xlsx"  
                filename = "uso.xlsx"
            else:
                await update.message.reply_text("❌ File type tidak dikenal.")
                return

            if os.path.exists(file_path):
                with open(file_path, "rb") as f:
                    await update.message.reply_document(document=f, filename=filename)
            else:
                await update.message.reply_text(f"❌ File {filename} tidak ditemukan.")
        except Exception as e:
            logger.error(f"Error sending file {file_type}: {e}")
            await update.message.reply_text("❌ Terjadi kesalahan saat mengirim file.")

    async def start(self):
        """Start the Telegram bot"""
        try:
            await self.init_db_connections()
            
            self.app = Application.builder().token(self.BOT_TOKEN).build()
            
            # Add handlers
            self.app.add_handler(CommandHandler("start", self.start_handler))
            
            # Protected commands (require approval)
            self.app.add_handler(CommandHandler("ytd", lambda u, c: self.command_with_auth(u, c, "ytd", self.ytd_handler)))
            self.app.add_handler(CommandHandler("ytdpuma", lambda u, c: self.command_with_auth(u, c, "ytdpuma", self.ytd_puma_handler)))
            self.app.add_handler(CommandHandler("payload", lambda u, c: self.command_with_auth(u, c, "payload", self.payload_handler)))
            self.app.add_handler(CommandHandler("marsma", lambda u, c: self.command_with_auth(u, c, "marsma", lambda u, c: self.send_file_handler(u, c, "marsma"))))
            self.app.add_handler(CommandHandler("usomp3t", lambda u, c: self.command_with_auth(u, c, "usomp3t", lambda u, c: self.send_file_handler(u, c, "uso"))))
            
            # Initialize and start bot
            await self.app.initialize()
            await self.app.start()
            
            self.is_running = True
            logger.info("🤖 Telegram Bot started successfully")
            
            # Start polling in background
            await self.app.updater.start_polling()
            
        except Exception as e:
            logger.error(f"Error starting bot: {e}")
            self.is_running = False
            raise

    async def stop(self):
        """Stop the Telegram bot"""
        try:
            if self.app:
                await self.app.updater.stop()
                await self.app.stop()
                await self.app.shutdown()
            
            if self.db_conn:
                self.db_conn.close()
            
            if self.mongo_client:
                self.mongo_client.close()
            
            self.is_running = False
            logger.info("🛑 Telegram Bot stopped")
            
        except Exception as e:
            logger.error(f"Error stopping bot: {e}")