from flask import Flask, render_template, url_for
import random

app = Flask(__name__)

@app.route('/') 
def index():
    images = [
        "https://i.pinimg.com/originals/ea/8b/13/ea8b137fbc46bea2f12cc9087e57053d.gif",
        "https://media.tenor.com/13MO7LUAShwAAAAM/fadding-cat.gif",
    ]
    url = random.choice(images)
    return render_template('index.html', url=url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
