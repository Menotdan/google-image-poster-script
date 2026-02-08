from discord_webhook import DiscordWebhook, DiscordEmbed

class DiscordSender:
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    def send_message_with_image_embed(self, message, image_url):
        webhook = DiscordWebhook(url=self.webhook_url, rate_limit_retry=True, content = message)
        image_embed = DiscordEmbed()
        image_embed.set_image(url=image_url)
        
        webhook.add_embed(image_embed)
        webhook.execute()
        pass