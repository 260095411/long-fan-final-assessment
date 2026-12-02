"""Week 6 — one news desk, four stages.

Run from this folder:
    python app.py
then open http://127.0.0.1:5000/

Stage 1  search only
Stage 2  + sort by date or title
Stage 3  + relevance score, used as the default order
Stage 4  + date range and six text filters
"""

from flask import Flask, jsonify, render_template, request

import news_client as news

app = Flask(__name__)

STAGES = {
    1: {"title": "Stage 1 — search", "sort": False, "score": False, "filters": False},
    2: {"title": "Stage 2 — two sorts", "sort": True, "score": False, "filters": False},
    3: {"title": "Stage 3 — relevance", "sort": True, "score": True, "filters": False},
    4: {"title": "Stage 4 — filters", "sort": True, "score": True, "filters": True},
}


@app.route("/")
def home():
    return render_template("index.html", stage=1, features=STAGES[1])


@app.route("/stage-<int:number>")
def stage(number: int):
    features = STAGES.get(number)
    if features is None:
        return render_template("index.html", stage=1, features=STAGES[1])
    return render_template("index.html", stage=number, features=features)


@app.route("/api/news")
def api_news():
    number = request.args.get("stage", 1, type=int)
    features = STAGES.get(number, STAGES[1])

    query = request.args.get("q", "").strip()
    if not query:
        return jsonify({"error": "Type something to search for."}), 400

    try:
        articles = news.fetch(query, request.args.get("size", 20, type=int))
    except news.NewsError as error:
        return jsonify({"error": str(error)}), 502

    if features["score"]:
        articles = news.with_scores(articles, query)

    fetched = len(articles)

    if features["filters"]:
        articles = [article for article in articles if news.keep(article, request.args)]

    order = request.args.get("sort", "relevance" if features["score"] else "date")
    if not features["sort"]:
        order = "date"
    articles = news.sort_articles(articles, order)

    return jsonify({
        "stage": number,
        "query": query,
        "fetched": fetched,
        "count": len(articles),
        "articles": articles,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
