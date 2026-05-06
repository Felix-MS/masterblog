from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)


def fetch_posts():
    with open('posts.json', 'r') as f:
        return json.load(f)


def save_posts(posts):
    with open('posts.json', 'w') as f:
        json.dump(posts, f, indent=4)


@app.route('/')
def index():
    blog_posts = fetch_posts()
    return render_template('index.html', posts=blog_posts)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        content = request.form.get('content')

        blog_posts = fetch_posts()
        
        # Generate a new unique ID
        if blog_posts:
            new_id = max(post['id'] for post in blog_posts) + 1
        else:
            new_id = 1
        
        new_post = {
            'id': new_id,
            'author': author,
            'title': title,
            'content': content,
            'likes': 0
        }
        
        blog_posts.append(new_post)
        save_posts(blog_posts)
        
        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/delete/<int:post_id>')
def delete(post_id):
    blog_posts = fetch_posts()
    
    # Filter out the post with the given ID
    blog_posts = [post for post in blog_posts if post['id'] != post_id]
    
    save_posts(blog_posts)
    
    return redirect(url_for('index'))


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    # Fetch the blog posts from the JSON file
    blog_posts = fetch_posts()
    post = next((item for item in blog_posts if item["id"] == post_id), None)
    
    if post is None:
        # Post not found
        return "Post not found", 404
    
    if request.method == 'POST':
        # Update the post in the JSON file
        post['author'] = request.form.get('author')
        post['title'] = request.form.get('title')
        post['content'] = request.form.get('content')
        
        save_posts(blog_posts)
        # Redirect back to index
        return redirect(url_for('index'))

    # Else, it's a GET request
    # So display the update.html page
    return render_template('update.html', post=post)


@app.route('/like/<int:post_id>')
def like(post_id):
    blog_posts = fetch_posts()
    post = next((item for item in blog_posts if item["id"] == post_id), None)

    if post:
        # Increment the 'likes' value, handle if 'likes' key doesn't exist for old posts
        post['likes'] = post.get('likes', 0) + 1
        save_posts(blog_posts)

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
