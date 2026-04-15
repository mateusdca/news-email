import requests
from send_email import send_email

api_key = "d1e9b0847fda41a0b5fab2e8f65faecf"
url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=d1e9b0847fda41a0b5fab2e8f65faecf"

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"]:
    if article["title"] is not None:
        body = body + article["title"] + "\n" + article["description"] + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)
