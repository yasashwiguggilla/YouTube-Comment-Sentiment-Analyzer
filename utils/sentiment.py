from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def context_aware_sentiment(comment, context):
    score = analyzer.polarity_scores(comment)["compound"]

    # Base sentiment
    if score >= 0.05:
        sentiment = "Positive"
    elif score <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    # Context-aware adjustment
    context = context.lower()

    negative_context = ["problem", "issue", "error", "fail", "not working"]
    positive_context = ["tutorial", "solution", "guide", "explained", "helpful"]

    if sentiment == "Positive" and any(w in context for w in negative_context):
        sentiment = "Neutral"

    if sentiment == "Negative" and any(w in context for w in positive_context):
        sentiment = "Neutral"

    return sentiment
