# flask is a lightweight python web framework (connect python functions to URLs)
# web server can listen for browser requests, run Python code and send back a response (HTML, JSON, etc)

from flask import Flask, render_template, request
# render_template allows you to return an HTML file from templates/ folder
# so instead of printing to terminal, a page is displayed
# request lets python code access data sent by the browser
from clean_text import clean_text
from count_words import count_words

app = Flask(__name__) # creates the Flask app adn tells it where it lives

def compute_stats(text: str): # type hint - text should be a string
    words = clean_text(text) # clean_text returns a list of words like ["hello", "world"]
    frequency = count_words(words) # count_words returns a dict like {"hello": 2, "world": 1}

    total_words = sum(frequency.values()) # calculates total words
    unique_words = len(frequency) # calculates unique words

    most_common_word = None
    most_common_count = 0
    if frequency: # edge case: only calculate if frequency dictionary isnt empty
        most_common_word, most_common_count = max(frequency.items(),key=lambda item: item[1])
        most_common_count = frequency[most_common_word]

    return {
        "total_words": total_words,
        "unique_words": unique_words,
        "most_common_word": most_common_word,
        "most_common_count": most_common_count,
    }

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")
# when someone visits / (the homepage)
# using a normal browser request (GET)
# Flask runs index()
# and returns the index.html page
@app.route("/analyse", methods=["POST"])
def analyse():
    text = request.form.get("text", "")
    stats = compute_stats(text)
    return render_template("result.html", text=text, stats=stats) # grabs the form field called "text", If it doesn’t exist, it uses an empty string
# POST is what browsers use to submit data (like a form)
# send what the user typed to /analyse
# using post
if __name__ == "__main__":
    app.run(debug=True)

# only start the server if we run python app.py
# debug=True auto-reloads when you change code and gives helpful error pages