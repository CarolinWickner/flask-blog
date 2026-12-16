import json

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


def fetch_post_by_id(post_id):
    # Return the post with the given ID, or None if it does not exist
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    for post in blog_posts:
        if post['id'] == post_id:
            return post

    return None


@app.route('/')
def index():
    # Load all blog posts and pass them to the template
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    # POST: the form was submitted, so save the new post
    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as file:
            blog_posts = json.load(file)

        # New ID = highest existing ID + 1 (or 1 if there are no posts yet)
        new_id = max(post["id"] for post in blog_posts) + 1 if blog_posts else 1

        # Build the new post from the form data
        new_post = {
            'id': new_id,
            'author': request.form.get('author'),
            'title': request.form.get('title'),
            'content': request.form.get('content'),
            'likes': 0
        }
        blog_posts.append(new_post)

        # Write the complete list back to the JSON file
        with open('blog_posts.json', 'w', encoding='utf-8') as file:
            json.dump(blog_posts, file, indent=4, ensure_ascii=False)

        return redirect(url_for('index'))

    # GET: show the empty form
    return render_template('add.html')


@app.route('/delete/<int:post_id>')
def delete(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    # Find the post with the given ID and remove it from the list
    for post in blog_posts:
        if post['id'] == post_id:
            blog_posts.remove(post)
            break

    # Save the remaining posts
    with open('blog_posts.json', 'w', encoding='utf-8') as file:
        json.dump(blog_posts, file, indent=4, ensure_ascii=False)

    return redirect(url_for('index'))


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    # Fetch the post with the given ID from the JSON file
    post = fetch_post_by_id(post_id)
    if post is None:
        # Post not found
        return "Post not found", 404

    if request.method == 'POST':
        # Update the post in the JSON file
        with open('blog_posts.json', 'r', encoding='utf-8') as file:
            blog_posts = json.load(file)

        # Overwrite the old values with the form data, the ID stays the same
        for blog_post in blog_posts:
            if blog_post['id'] == post_id:
                blog_post['author'] = request.form.get('author')
                blog_post['title'] = request.form.get('title')
                blog_post['content'] = request.form.get('content')
                break

        with open('blog_posts.json', 'w', encoding='utf-8') as file:
            json.dump(blog_posts, file, indent=4, ensure_ascii=False)

        return redirect(url_for('index'))

    # Else, it's a GET request, display the update.html page
    return render_template('update.html', post=post)


@app.route('/like/<int:post_id>')
def like(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as file:
        blog_posts = json.load(file)

    # Find the post with the given ID and add one like
    for post in blog_posts:
        if post['id'] == post_id:
            post['likes'] += 1
            break

    # Save the updated posts
    with open('blog_posts.json', 'w', encoding='utf-8') as file:
        json.dump(blog_posts, file, indent=4, ensure_ascii=False)

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001, debug=True)
