from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8722182234:AAGzuB1Rj0XZB70I4UYcwA_0DKSoST6lTsk"

TEXT = """👋 Привет! Меня зовут ww, я делаю цифровые инструменты для бизнеса.

🛠 *Что я создаю:*
Офлайн веб-каталоги для компаний — удобное приложение которое открывается прямо в браузере, без интернета и без установки. Ваши менеджеры и торговые представители всегда имеют весь ассортимент под рукой.

📂 *Мои работы:*
- Beltums LED каталог — 300+ позиций светодиодной продукции. Поиск, фильтры по категориям, цены, характеристики, фото товаров.

✅ *Подойдёт если у вас:*
— Много товаров и менеджеры путаются в прайсе
— Продажи идут офлайн или в местах без интернета
— Хотите выглядеть профессионально перед клиентом

💰 *Стоимость:*
— Базовый каталог — дизайн как у Beltums (тёмная тема, фиолетово-жёлтые цвета)
— Индивидуальный дизайн — цвета, шрифты и стиль под ваш бренд — + доплата
— Стоимость обсуждается индивидуально 🤝

💬 Заинтересовало? Напишите мне → @sultanovaiku"""

WORKS_TEXT = """📂 *Мои работы:*

1️⃣ *Beltums LED каталог*
300+ позиций светодиодной продукции
Поиск, фильтры, цены, характеристики, фото
👉 [Открыть каталог](https://toobeo.github.io/portfolio/beltums-3-3.html)

3️⃣ *MangaKura — Аниме магазин*
👉 [Открыть сайт](https://toobeo.github.io/portfolio/mangakurafull.html)

4️⃣ *NexGear — Техника и гаджеты*
👉 [Открыть сайт](https://toobeo.github.io/portfolio/nexgear_storefront_8.html)

5️⃣ *Wheelhaus — Авто товары*
👉 [Открыть сайт](https://toobeo.github.io/portfolio/wheelhaus.html)

🗂 *Весь GitHub:*
👉 [github.com/toobeo](https://github.com/toobeo/portfolio)"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("📂 Мои работы", callback_data="works")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(TEXT, parse_mode="Markdown", reply_markup=reply_markup)

async def works(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = [
        [InlineKeyboardButton("🌐 Открыть каталог Beltums", url="https://toobeo.github.io/portfolio/beltums-3-3.html")],
        [InlineKeyboardButton("🎌 MangaKura", url="https://toobeo.github.io/portfolio/mangakurafull.html")],
        [InlineKeyboardButton("💻 NexGear", url="https://toobeo.github.io/portfolio/nexgear_storefront_8.html")],
        [InlineKeyboardButton("🚗 Wheelhaus", url="https://toobeo.github.io/portfolio/wheelhaus.html")],
        [InlineKeyboardButton("🗂 GitHub портфолио", url="https://github.com/toobeo/portfolio")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(WORKS_TEXT, parse_mode="Markdown", reply_markup=reply_markup)

async def back(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = [[InlineKeyboardButton("📂 Мои работы", callback_data="works")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(TEXT, parse_mode="Markdown", reply_markup=reply_markup)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(works, pattern="^works$"))
app.add_handler(CallbackQueryHandler(back, pattern="^back$"))
app.run_polling()
