import requests
from send_email import send_email

topic = "techcrunch"
api_key = "d1e9b0847fda41a0b5fab2e8f65faecf"
url = ("https://newsapi.org/v2/top-headlines?"
       f"sources={topic}&"
       "apiKey=d1e9b0847fda41a0b5fab2e8f65faecf&"
       "language=en")

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = ("Subject: Today news"
                + "\n"
                + (body + article["title"]
                + "\n"
                + article["description"]
                + "\n"
                + article["url"]
                + 2*"\n"))

body = body.encode("utf-8")
send_email(message=body)
