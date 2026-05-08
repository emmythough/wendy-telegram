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
        session = client.beta.sessions.create(
            agent=os.environ["WENDY_AGENT_ID"],
            environment_id=os.environ["WENDY_ENV_ID"]
        )
        sessions[user_id] = session.id

    agent_reply = ""
    with client.beta.sessions.events.stream(session_id=sessions[user_id]) as stream:
        client.beta.sessions.events.send(
            session_id=sessions[user_id],
            events=[{
                "type": "user.message",
                "content": [{"type": "text", "text": text}]
            }]
        )
        for event in stream:
            if event.type == "agent.message":
                for block in event.content:
                    if block.type == "text":
                        agent_reply += block.text
            elif event.type == "session.status_idle":
                break

    if agent_reply:
        await update.message.reply_text(agent_reply)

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
