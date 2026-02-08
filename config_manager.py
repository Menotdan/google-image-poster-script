import configparser

class ConfigManager:
    def __init__(self):
        self.config = self.get_config_or_fail()
        self.discord_webhook_url = self.get_discord_webhook_url_or_fail()
        self.search_api_key = self.get_search_api_key_or_fail()

    def get_discord_webhook_url_or_fail(self):
        discord_webhook_url = self.config.get("DiscordWebhook", "WebhookUrl", fallback=None)
        if discord_webhook_url is None:
            self.fail_with_message("No Discord Webhook URL provided!")
        
        return discord_webhook_url

    def get_search_api_key_or_fail(self):
        search_api_key = self.config.get("SearchApi", "ApiKey", fallback=None)
        if search_api_key is None:
            self.fail_with_message("No SearchApi API key provided!")
        
        return search_api_key

    def get_config_or_fail(self):
        config = configparser.ConfigParser()
        if len(config.read("config.ini")) != 1:
            self.fail_with_message("No SearchApi API key provided!")

        return config

    def fail_with_message(self, message):
        print(message)
        exit()