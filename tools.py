tools = [
    {
        "type": "function",
        "function": {
            "name": "scrape_url",
            "description": "Scrape text from a url",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "url from which text should be scraped"
                    }
                },
                "required": ["url"]
            }
        }
    }
]