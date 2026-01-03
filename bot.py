import os
import subprocess
from aiogram import Bot, Dispatcher, executor, types

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start(msg: types.Message):
    await msg.answer("👋 Салом! Видео ташла ёки Instagram линк юбор.")

@dp.message_handler(content_types=types.ContentType.VIDEO)
async def video_to_audio(message: types.Message):
    video = message.video
    file = await bot.get_file(video.file_id)

    video_path = "video.mp4"
    audio_path = "audio.mp3"

    await bot.download_file(file.file_path, video_path)
    subprocess.run(["ffmpeg", "-i", video_path, audio_path])

    await message.answer_audio(types.InputFile(audio_path))

@dp.message_handler()
async def insta(message: types.Message):
    if message.text and "instagram.com" in message.text:
        await message.answer("⏳ Юклаб оляпман...")
        subprocess.run(["yt-dlp", message.text, "-o", "insta.mp4"])
        await message.answer_video(types.InputFile("insta.mp4"))

if __name__ == "__main__":
    executor.start_polling(dp)
