from fastapi import FastAPI, APIRouter, HTTPException, BackgroundTasks
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
import asyncio
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime
from telegram_bot import TelegramBotManager

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Initialize Telegram Bot Manager
bot_manager = TelegramBotManager()

# Create the main app without a prefix
app = FastAPI(title="Bot Telegram Admin Dashboard")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# === MODELS ===
class UserRegistration(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    chat_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    status: str = "pending"  # pending, approved, rejected
    registered_at: datetime = Field(default_factory=datetime.utcnow)
    approved_at: Optional[datetime] = None
    approved_by: Optional[str] = None

class UserAction(BaseModel):
    action: str  # approve, reject, block
    admin_username: str

class BotStats(BaseModel):
    total_users: int
    pending_users: int
    approved_users: int
    rejected_users: int
    blocked_users: int

# === API ENDPOINTS ===
@api_router.get("/")
async def root():
    return {"message": "Bot Telegram Admin API", "bot_status": "running" if bot_manager.is_running else "stopped"}

@api_router.get("/bot/stats", response_model=BotStats)
async def get_bot_stats():
    """Dapatkan statistik pengguna bot"""
    total_users = await db.users.count_documents({})
    pending_users = await db.users.count_documents({"status": "pending"})
    approved_users = await db.users.count_documents({"status": "approved"})
    rejected_users = await db.users.count_documents({"status": "rejected"})
    blocked_users = await db.users.count_documents({"status": "blocked"})
    
    return BotStats(
        total_users=total_users,
        pending_users=pending_users,
        approved_users=approved_users,
        rejected_users=rejected_users,
        blocked_users=blocked_users
    )

@api_router.get("/users", response_model=List[UserRegistration])
async def get_all_users():
    """Dapatkan semua pengguna yang terdaftar"""
    users = await db.users.find().sort("registered_at", -1).to_list(1000)
    return [UserRegistration(**user) for user in users]

@api_router.get("/users/pending", response_model=List[UserRegistration])
async def get_pending_users():
    """Dapatkan pengguna yang menunggu approval"""
    users = await db.users.find({"status": "pending"}).sort("registered_at", -1).to_list(1000)
    return [UserRegistration(**user) for user in users]

@api_router.post("/users/{chat_id}/action")
async def user_action(chat_id: int, action: UserAction):
    """Approve, reject, atau block pengguna"""
    user = await db.users.find_one({"chat_id": chat_id})
    if not user:
        raise HTTPException(status_code=404, detail="User tidak ditemukan")
    
    if action.action not in ["approve", "reject", "block"]:
        raise HTTPException(status_code=400, detail="Action tidak valid")
    
    # Update status di database
    update_data = {
        "status": "approved" if action.action == "approve" else action.action,
        "approved_at": datetime.utcnow() if action.action == "approve" else None,
        "approved_by": action.admin_username
    }
    
    await db.users.update_one(
        {"chat_id": chat_id}, 
        {"$set": update_data}
    )
    
    # Kirim notifikasi ke user via bot
    if action.action == "approve":
        await bot_manager.send_message(chat_id, "✅ Selamat! Akses bot Anda telah disetujui admin. Sekarang Anda bisa menggunakan semua fitur bot.")
    elif action.action == "reject":
        await bot_manager.send_message(chat_id, "❌ Maaf, permintaan akses bot Anda ditolak admin.")
    elif action.action == "block":
        await bot_manager.send_message(chat_id, "🚫 Akses Anda telah diblokir oleh admin.")
    
    return {"status": "success", "message": f"User berhasil {action.action}"}

@api_router.post("/bot/start")
async def start_bot():
    """Mulai bot Telegram"""
    if bot_manager.is_running:
        return {"status": "already_running", "message": "Bot sudah berjalan"}
    
    await bot_manager.start()
    return {"status": "started", "message": "Bot berhasil dimulai"}

@api_router.post("/bot/stop")
async def stop_bot():
    """Hentikan bot Telegram"""
    if not bot_manager.is_running:
        return {"status": "already_stopped", "message": "Bot sudah berhenti"}
    
    await bot_manager.stop()
    return {"status": "stopped", "message": "Bot berhasil dihentikan"}

@api_router.get("/bot/logs")
async def get_bot_logs():
    """Dapatkan log aktivitas bot"""
    logs = await db.bot_logs.find().sort("timestamp", -1).limit(100).to_list(100)
    return logs

# === STARTUP EVENTS ===
@app.on_event("startup")
async def startup_event():
    """Jalankan bot saat aplikasi dimulai"""
    logger.info("🚀 Starting Telegram Bot Admin Dashboard...")
    
    # Start bot in background
    asyncio.create_task(bot_manager.start())
    
    logger.info("✅ Telegram Bot started successfully")

@app.on_event("shutdown")
async def shutdown_event():
    """Hentikan bot saat aplikasi ditutup"""
    logger.info("🛑 Shutting down Telegram Bot...")
    await bot_manager.stop()
    client.close()
    logger.info("✅ Shutdown complete")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)