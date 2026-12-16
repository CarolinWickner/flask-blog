import json

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


@app.route('/')
def index():
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as file:
            blog_posts = json.load(file)

        new_id = max(post["id"] for post in blog_posts) + 1 if blog_posts else 1

        new_post = {
            'id': new_id,
            'author': request.form.get('author'),
            'title': request.form.get('title'),
            'content': request.form.get('content')
        }
        blog_posts.append(new_post)

        with open('blog_posts.json', 'w', encoding='utf-8') as file:
            json.dump(blog_posts, file, indent=4, ensure_ascii=False)

        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/delete/<int:post_id>')
def delete(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    for post in blog_posts:
        if post['id'] == post_id:
            blog_posts.remove(post)
            break

    with open('blog_posts.json', 'w', encoding='utf-8') as file:
        json.dump(blog_posts, file, indent=4, ensure_ascii=False)

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001, debug=True)
