# Google Image Poster Script

This project uses a Discord webhook to post the first 100 images from a Google search result to a Discord channel with an optional message.

## Usage
To use this script, you will need:
1. A [SearchApi](https://www.searchapi.io/) account.
2. A Discord server with a webhook integration configured.
3. The [uv](https://docs.astral.sh/uv/) package manager.

To run:
1. Run `uv sync`.
2. Create a file named `config.ini` in the project folder. See below for information on the `config.ini` file.
3. When your config file is set up, run `uv run main.py`. This will run a search request for the image query you configured, and then it will send the images to your discord webhook in batches of 5, with a delay of 5 seconds between each batch.

## `config.ini`
The `config.ini` file has three sections with a total of 4 options, all of which are required for the program to run.

### `SearchApi`
- `ApiKey`: This is your API key from SearchApi. To get this, you will need to create a SearchApi account and then log in and copy your API key.

### `DiscordWebhook`
- `WebhookUrl`: This is the webhook URL for the Discord webhook you want to send the images to. To get this, you will need a webhook integration configured in your Discord server, and then you will need to copy the webhook URL.

### `Content`
- `Message`: This is the text that will be included in each message that is sent to the Discord webhook. This can be empty, but the option must be present.

- `SearchQuery`: This is the text that will be searched from Google to find the images that will be sent to the Discord webhook.