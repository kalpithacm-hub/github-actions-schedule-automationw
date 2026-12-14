import requests
import datetime

print("Fetching articles from dev.to...")

url = "https://dev.to/api/articles?per_page=5"
response = requests.get(url)
articles = response.json()

with open("articles.md", "w") as file:
    file.write("# Latest Articles from dev.to\n\n")
    file.write(f"Updated on: {datetime.datetime.now()}\n\n")
    for article in articles:
        file.write(f"- [{article['title']}]({article['url']})\n")

print("Articles saved to articles.md")
