from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import requests
from datetime import datetime
import os

# ==========================================
# TOKEN Y CANAL
# ==========================================
TOKEN = os.getenv("TELEGRAM_TOKEN")

CANAL = "@rosportcryptobot"

ultimo_precio_btc = None


# ==========================================
# OBTENER PRECIO
# ==========================================
def obtener_precio(simbolo):

    url = f"https://api.binance.com/api/v3/ticker/price?symbol={simbolo}USDT"

    response = requests.get(url)

    data = response.json()

    return float(data["price"])


# ==========================================
# START
# ==========================================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    mensaje = (
        "🔥 RO_SPORT CRYPTO BOT 🚀\n\n"
        "Comandos:\n\n"
        "/bitcoin\n"
        "/top\n"
        "/miedo\n"
        "/tendencias\n"
        "/publicar"
    )

    await update.message.reply_text(mensaje)


# ==========================================
# BITCOIN
# ==========================================
async def bitcoin(update: Update, context: ContextTypes.DEFAULT_TYPE):

    precio = obtener_precio("BTC")

    mensaje = (
        f"💰 Bitcoin BTC\n\n"
        f"${precio:,.2f} USD 🚀"
    )

    await update.message.reply_text(mensaje)


# ==========================================
# TOP CRYPTOS
# ==========================================
async def top(update: Update, context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.binance.com/api/v3/ticker/24hr"

    data = requests.get(url).json()

    monedas = []

    for item in data:

        symbol = item["symbol"]

        if symbol.endswith("USDT"):

            cambio = float(item["priceChangePercent"])

            monedas.append((symbol, cambio))

    monedas = sorted(
        monedas,
        key=lambda x: x[1],
        reverse=True
    )[:10]

    texto = "📈 TOP 10 CRYPTOS 24H\n\n"

    for symbol, cambio in monedas:

        texto += f"🚀 {symbol}: {cambio:.2f}%\n"

    await update.message.reply_text(texto)


# ==========================================
# FEAR & GREED
# ==========================================
async def miedo(update: Update, context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.alternative.me/fng/"

    data = requests.get(url).json()

    valor = data["data"][0]["value"]

    estado = data["data"][0]["value_classification"]

    texto = (
        "😱 FEAR & GREED INDEX\n\n"
        f"Valor: {valor}/100\n"
        f"Estado: {estado}"
    )

    await update.message.reply_text(texto)


# ==========================================
# TENDENCIAS
# ==========================================
async def tendencias(update: Update, context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.coingecko.com/api/v3/search/trending"

    data = requests.get(url).json()

    texto = "🔥 CRYPTOS EN TENDENCIA\n\n"

    for item in data["coins"][:7]:

        coin = item["item"]

        texto += f"🚀 {coin['name']} ({coin['symbol']})\n"

    await update.message.reply_text(texto)


# ==========================================
# PUBLICAR MANUAL
# ==========================================
async def publicar(update: Update, context: ContextTypes.DEFAULT_TYPE):

    precio = obtener_precio("BTC")

    mensaje = (
        "🚨 ALERTA CRYPTO 🚨\n\n"
        f"💰 Bitcoin actual:\n"
        f"${precio:,.2f} USD 🚀\n\n"
        "🔥 RO_SPORT CRYPTO"
    )

    await context.bot.send_message(
        chat_id=CANAL,
        text=mensaje
    )

    await update.message.reply_text(
        "✅ Publicado en el canal."
    )


# ==========================================
# AUTO BTC
# ==========================================
async def auto_bitcoin(context: ContextTypes.DEFAULT_TYPE):

    precio = obtener_precio("BTC")

    hora = datetime.now().strftime("%H:%M")

    mensaje = (
        "🚨 ACTUALIZACIÓN BTC 🚨\n\n"
        f"💰 Bitcoin:\n"
        f"${precio:,.2f} USD 🚀\n\n"
        f"⏰ Hora: {hora}\n\n"
        "🔥 RO_SPORT CRYPTO"
    )

    await context.bot.send_message(
        chat_id=CANAL,
        text=mensaje
    )


# ==========================================
# AUTO TOP
# ==========================================
async def auto_top(context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.binance.com/api/v3/ticker/24hr"

    data = requests.get(url).json()

    monedas = []

    for item in data:

        symbol = item["symbol"]

        if symbol.endswith("USDT"):

            cambio = float(item["priceChangePercent"])

            monedas.append((symbol, cambio))

    monedas = sorted(
        monedas,
        key=lambda x: x[1],
        reverse=True
    )[:5]

    texto = "📈 TOP CRYPTOS DEL MOMENTO\n\n"

    for symbol, cambio in monedas:

        texto += f"🚀 {symbol}: {cambio:.2f}%\n"

    texto += "\n🔥 RO_SPORT CRYPTO"

    await context.bot.send_message(
        chat_id=CANAL,
        text=texto
    )


# ==========================================
# AUTO FEAR & GREED
# ==========================================
async def auto_miedo(context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.alternative.me/fng/"

    data = requests.get(url).json()

    valor = data["data"][0]["value"]

    estado = data["data"][0]["value_classification"]

    texto = (
        "😱 FEAR & GREED INDEX\n\n"
        f"Valor: {valor}/100\n"
        f"Estado: {estado}\n\n"
        "🔥 RO_SPORT CRYPTO"
    )

    await context.bot.send_message(
        chat_id=CANAL,
        text=texto
    )


# ==========================================
# AUTO TENDENCIAS
# ==========================================
async def auto_tendencias(context: ContextTypes.DEFAULT_TYPE):

    url = "https://api.coingecko.com/api/v3/search/trending"

    data = requests.get(url).json()

    texto = "🔥 TENDENCIAS CRYPTO\n\n"

    for item in data["coins"][:5]:

        coin = item["item"]

        texto += f"🚀 {coin['name']} ({coin['symbol']})\n"

    texto += "\n🔥 RO_SPORT CRYPTO"

    await context.bot.send_message(
        chat_id=CANAL,
        text=texto
    )


# ==========================================
# ALERTAS GRANDES BTC
# ==========================================
async def alertas_grandes(context: ContextTypes.DEFAULT_TYPE):

    global ultimo_precio_btc

    precio_actual = obtener_precio("BTC")

    if ultimo_precio_btc is None:

        ultimo_precio_btc = precio_actual
        return

    cambio = (
        (precio_actual - ultimo_precio_btc)
        / ultimo_precio_btc
    ) * 100

    # SUBIDA FUERTE
    if cambio >= 1:

        mensaje = (
            "🚀 BTC SE DISPARA 🚀\n\n"
            f"Bitcoin subió {cambio:.2f}%\n\n"
            f"💰 Precio actual:\n"
            f"${precio_actual:,.2f} USD\n\n"
            "🔥 RO_SPORT CRYPTO"
        )

        await context.bot.send_message(
            chat_id=CANAL,
            text=mensaje
        )

        ultimo_precio_btc = precio_actual

    # CAÍDA FUERTE
    elif cambio <= -1:

        mensaje = (
            "🔻 BTC CAE FUERTE 🔻\n\n"
            f"Bitcoin cayó {abs(cambio):.2f}%\n\n"
            f"💰 Precio actual:\n"
            f"${precio_actual:,.2f} USD\n\n"
            "🔥 RO_SPORT CRYPTO"
        )

        await context.bot.send_message(
            chat_id=CANAL,
            text=mensaje
        )

        ultimo_precio_btc = precio_actual


# ==========================================
# APP
# ==========================================
app = ApplicationBuilder().token(TOKEN).build()


# ==========================================
# COMANDOS
# ==========================================
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("bitcoin", bitcoin))
app.add_handler(CommandHandler("top", top))
app.add_handler(CommandHandler("miedo", miedo))
app.add_handler(CommandHandler("tendencias", tendencias))
app.add_handler(CommandHandler("publicar", publicar))


# ==========================================
# PUBLICACIONES AUTOMÁTICAS
# ==========================================

# BTC cada 15 min
app.job_queue.run_repeating(
    auto_bitcoin,
    interval=900,
    first=5
)

# TOP cryptos cada 30 min
app.job_queue.run_repeating(
    auto_top,
    interval=1800,
    first=10
)

# Fear & Greed cada 4 horas
app.job_queue.run_repeating(
    auto_miedo,
    interval=14400,
    first=20
)

# Tendencias cada 1 hora
app.job_queue.run_repeating(
    auto_tendencias,
    interval=3600,
    first=15
)

# ALERTAS GRANDES BTC cada 5 min
app.job_queue.run_repeating(
    alertas_grandes,
    interval=300,
    first=30
)


print("🔥 RO_SPORT ALERT SYSTEM FUNCIONANDO...")


app.run_polling()