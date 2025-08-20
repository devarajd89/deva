import os
import logging
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv
from utils.bot import run_agent
import asyncio
from agents import SQLiteSession
# Set up basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv()

# Initialize your app with your bot token
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Listen only to Direct Messages (IM)
@app.message("")
def handle_direct_message(message, say):
    """Handle direct messages only"""
    channel_id = message.get('channel', '')
    
    # Only respond to Direct Messages (channel ID starts with 'D')
    if not channel_id.startswith('D'):
        return
    
    text = message.get('text', '')
    user_id = message.get('user', '')
    
    # Don't respond to empty messages or messages from bots
    if not text or message.get('bot_id'):
        return
    
    logger.info(f"Received DM from {user_id}: {text}")
    print(f"📧 Message from User ID: {user_id}")

    ## Bot Code Starts Here

    response = asyncio.run(run_agent(text, user_id))

    ## Bot Code Ends Here

    # Echo the message back
    say(f"Echo: {response}")
    logger.info(f"Responded to {user_id}")
    print(f"✅ Responded to User ID: {user_id}")

# Start your app
if __name__ == "__main__":
    # Verify environment variables
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    app_token = os.environ.get("SLACK_APP_TOKEN")
    
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN environment variable is required")
        exit(1)
    
    if not app_token:
        print("❌ SLACK_APP_TOKEN environment variable is required for Socket Mode")
        exit(1)
    
    try:
        handler = SocketModeHandler(app, app_token)
        print("✅ Slack bot is running in Socket Mode!")
        print("📱 Send me a Direct Message and I'll echo it back!")
        handler.start()
    except Exception as e:
        logger.error(f"Failed to start bot: {e}")
        print(f"❌ Error starting bot: {e}")
        exit(1)