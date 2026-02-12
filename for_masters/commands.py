from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from database.create_user import get_user, insert_location

from for_masters.reply_btns import markup as location_markup

router = Router()

@router.callback_query(lambda c: c.data=="master")
async def sign_in_master(call: CallbackQuery):
    await call.answer(text="qabul qilindi")
    await call.message.delete()
    await call.message.answer(text=f"Shaxsiy kabinetga xush kelibsiz 😎\n\n"
                                   f"Iltimos ustaxona joylashuvini yuboring!",reply_markup=location_markup)



@router.message(F.location)
async def location_handler(msg: Message):
    insert_location(user_id=get_user(telegram_id=msg.from_user.id), lat=f"{msg.location.latitude:.3f}", lon=f"{msg.location.longitude:.3f}")
    await msg.answer(text="Kordinatalar qabul qilindi")

