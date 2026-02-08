from config_manager import ConfigManager
from discord_sender import DiscordSender
from search_api import SearchApi
import time

def main():
    config = ConfigManager()
    discord = DiscordSender(config.discord_webhook_url)
    search_api = SearchApi(config.search_api_key)

    image_links = search_api.do_image_search("Osu beatmaps")
    if image_links is None:
        print("Failed to get image links!")
        return
    
    for batch in make_batches(image_links, batch_size=5):
        time.sleep(5)
        for image in batch:
            discord.send_message_with_image_embed("Here is an osu beatmap image:", image)

def make_batches(links, batch_size):
    for i in range(0, len(links), batch_size):
        yield links[i:i + batch_size]


if __name__ == "__main__":
    main()
