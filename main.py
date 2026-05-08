import os
import anthropic
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    filters,
    ContextTypes
)

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
sessions = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey Emmy.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text
    
    print(f"Received message from {user_id}: {text}", flush=True)

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action="typing"
    )

    if user_id not in sessions:
        session = client.beta.managed_sessions.create(
            agent_id=os.environ["WENDY_AGENT_ID"],
            environment_id=os.environ["WENDY_ENV_ID"]
        )
        sessions[user_id] = session.id

    response = client.beta.managed_sessions.events.create(
        session_id=sessions[user_id],
        type="user_message",
        content=text
    )

    await update.message.reply_text(response.content)

def main():
    app = ApplicationBuilder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 8080)),
        url_path="webhook",
        webhook_url=f"{os.environ.get('WEBHOOK_URL', os.environ.get('RENDER_EXTERNAL_URL', ''))}/webhook"
    )

if __name__ == "__main__":
    main()
