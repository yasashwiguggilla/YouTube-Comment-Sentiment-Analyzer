from flask import Flask, render_template, request
from utils.youtube import get_comments, get_video_captions
from utils.sentiment import context_aware_sentiment

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []

    if request.method == "POST":
        video_url = request.form["video_url"]

        comments, video_id = get_comments(video_url)
        context = ""

        if video_id:
            try:
                context = get_video_captions(video_id)
                context = context[:2000]  # limit context size
            except:
                context = ""

        for c in comments:
            sentiment = context_aware_sentiment(c, context)
            results.append({
                "comment": c,
                "sentiment": sentiment
            })

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
