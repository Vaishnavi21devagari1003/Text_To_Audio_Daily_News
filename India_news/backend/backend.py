from flask import Flask, jsonify, request
import feedparser

app = Flask(__name__)

# Top-level news source mapping
NEWS_SOURCES = {
    "national": {  # India
        "general": "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
        "sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-IN&gl=IN&ceid=IN:en",
        "entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-IN&gl=IN&ceid=IN:en",
        "health": "https://news.google.com/rss/headlines/section/topic/HEALTH?hl=en-IN&gl=IN&ceid=IN:en",
        "business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en",
        "technology": "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-IN&gl=IN&ceid=IN:en"
    },
    "international": {  # Worldwide
        "general": "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en",
        "sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-US&gl=US&ceid=US:en",
        "entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-US&gl=US&ceid=US:en",
        "health": "https://news.google.com/rss/headlines/section/topic/HEALTH?hl=en-US&gl=US&ceid=US:en",
        "business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-US&gl=US&ceid=US:en",
        "technology": "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-US&gl=US&ceid=US:en"
    }
}

@app.route("/news")
def get_news():
    scope = request.args.get("scope", "national").lower()  # national / international
    category = request.args.get("category", "general").lower()

    rss_url = NEWS_SOURCES.get(scope, NEWS_SOURCES["national"]).get(
        category, NEWS_SOURCES["national"]["general"]
    )

    feed = feedparser.parse(rss_url)

    news_list = []
    for entry in feed.entries[:5]:
        news_list.append({
            "title": entry.title,
            "link": entry.link
        })

    return jsonify(news_list)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, threaded=True)
