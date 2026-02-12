from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database.create_user import select_user_tb

router = Router()

@router.message(Command(commands=["admin"]))
async def enter_admin_sistem(msg: Message):
    await msg.answer(f"/admin - admin panel ro'yxati 🔑,\n"
                     f"/count - foydalanuvchilar soni 🔢,\n"
                     f"/watch_users - foydalanuvchilar ro'yxati 📋")

@router.message(Command(commands=["count"]))
async def users_count(msg: Message):
    users = select_user_tb()
    await msg.answer(text=f"{len(users)} ta foydalanuvchi aniqlandi ✅.")

@router.message(Command(commands=["watch_users"]))
async def watch_users(msg: Message):
    users = select_user_tb()
    for user in users:
        await msg.answer(text=f"🆔 {user[0]}\n🔍 NAME: {user[2].title()}\n☎️ PHONE NUMBER: {user[3]}\n📱 TELEGRAM ID: {user[1]}")