from config_manager import ConfigManager
from discord_sender import DiscordSender

def main():
    config = ConfigManager()
    discord = DiscordSender(config.discord_webhook_url)

if __name__ == "__main__":
    main()
