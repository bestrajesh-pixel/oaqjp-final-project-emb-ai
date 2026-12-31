"""Flask web application for IBM Watson NLP emotion detection."""

from flask import Flask, render_template, request
import requests

from EmotionDetection import emotion_detector


app = Flask(__name__)


@app.route("/")
def index():
    """Render the application page."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analyze the text supplied by the frontend."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    try:
        result = emotion_detector(text_to_analyze)
    except requests.exceptions.RequestException:
        return "The emotion service is unavailable. Please try again later.", 503
    if result["dominant_emotion"] is None:
        return "Invalid text. Please enter a statement to analyze.", 400

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. The dominant emotion is "
        f"{result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
