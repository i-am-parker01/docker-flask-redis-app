from flask import Flask, render_template
import redis, random

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

quotes = [
    "One Week they hate me another week they hate me both the weeks i make money",
    "OneArk by Parker is Great!!",
    "The best way to predict the future is to invent it.",
    "Code is like humor. When you have to explain it, it’s bad.",
    "In theory, theory and practice are the same. In practice, they’re not.",
    "Before software can be reusable, it first has to be usable.",
    "Parker is Great",
]

@app.route('/')
def home():
    visits = cache.incr('counter')
    quote = random.choice(quotes)
    return render_template('index.html', quote=quote, visits=visits)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
