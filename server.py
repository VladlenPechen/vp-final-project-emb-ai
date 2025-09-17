"""
Flask application for emotion detection.

This module provides a web API for analyzing emotions in text using
the emotion detection functionality.
"""
from flask import Flask, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Analyze the emotion of provided text.
    
    Returns:
        str: A formatted string containing emotion analysis results
             or error message if analysis fails.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    if not text_to_analyze:
        return "No text provided for analysis"
    emotion_result = emotion_detector(text_to_analyze)
    if emotion_result is None:
        return "Error: Unable to analyze the emotion"

    if emotion_result.get('dominant_emotion') is None:
        return "Invalid text! Please try again!"
    resp = "For the given statement, the system response is "

    emotion_items = list(emotion_result.items())

    # Access specific items by index
    for i, (k, v) in enumerate(emotion_items):
        if i != len(emotion_items) - 1:
            resp += f"'{k}': {v}, "

    if resp.endswith(", "):
        resp = resp[:-2] + ". "

    last_value = emotion_items[-1][1]
    resp += f"The dominant emotion is {last_value}."

    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True, port=5000)
    