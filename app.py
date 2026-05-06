from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Initial sample data for the blog posts
posts = [
    {'id': 1, 'title': 'First Post', 'content': 'This is the content of the first post.', 'author': 'John Doe'},
    {'id': 2, 'title': 'Second Post', 'content': 'This is the content of the second post.', 'author': 'Jane Smith'}
]

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    post = next((p for p in posts if p['id'] == post_id), None)
    if post is None:
        return "Post not found", 404
    return render_template('post.html', post=post)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        author = request.form.get('author')
        if title and content and author:
            new_id = max(p['id'] for p in posts) + 1 if posts else 1
            posts.append({'id': new_id, 'title': title, 'content': content, 'author': author})
            return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/delete/<int:post_id>')
def delete(post_id):
    posts[:] = [p for p in posts if p['id'] != post_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
