import configparser

class ConfigManager:
    def __init__(self):
        self.config = self.get_config_or_fail()

        self.discord_webhook_url = self._get_config_or_fail(
            section = "DiscordWebhook",
            option = "WebhookUrl",
            fail_message="No Discord webhook URL provided!"
        )

        self.search_api_key = self._get_config_or_fail(
            section = "SearchApi",
            option = "ApiKey",
            fail_message = "No SearchApi API key provided!"
        )

        self.message_content = self._get_config_or_fail(
            section = "Content",
            option = "Message",
            fail_message = "No message content provided!"
        )

        self.search_query = self._get_config_or_fail(
            section = "Content",
            option = "SearchQuery",
            fail_message = "No search query provided!"
        )
    
    def _get_config_or_fail(self, section, option, fail_message):
        config = self.config.get(section, option, fallback=None)
        if config is None:
            self.fail_with_message(fail_message)
        
        return config

    def get_config_or_fail(self):
        config = configparser.ConfigParser()
        if len(config.read("config.ini")) != 1:
            self.fail_with_message("No config.ini found!")

        return config

    def fail_with_message(self, message):
        print(message)
        exit()