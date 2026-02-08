import requests

class SearchApi:
    search_url = "https://www.searchapi.io/api/v1/search"
    def __init__(self, api_key):
        self.api_key = api_key
    
    def do_image_search(self, query):
        try:
            results = requests.get(
                url = self.search_url,
                params = {
                    "engine": "google_images",
                    "api_key": self.api_key,
                    "q": query
                }
            ).json()

            return list(map(lambda image: image["original"]["link"], results["images"]))
        except Exception as e:
            print(f"Failed to do image search. Error: {e}")
            return None