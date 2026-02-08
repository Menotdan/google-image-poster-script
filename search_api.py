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

            return self._get_links_from_results(results)
        except Exception as e:
            print(f"Failed to do image search. Error: {e}")
            return None

    def _get_links_from_results(self, results):
        images_array = results["images"]
        links_array = []
        for image in images_array:
            links_array.append(image["original"]["link"])
        
        return links_array