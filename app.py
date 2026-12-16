import json

from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    return render_template('index.html', posts=blog_posts)


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001, debug=True)
