from pathlib import Path
from flask import Flask, render_template
from markupsafe import Markup

app = Flask(__name__)

@app.route('/')
def home():
    content_file = Path(__file__).resolve().parent / 'content' / 'home.html'
    content_html = content_file.read_text(encoding='utf-8')
    return render_template('index.html', content=Markup(content_html))

@app.route('/introduce')
def introduce():
    content_file = Path(__file__).resolve().parent / 'content' / 'introduce.html'
    content_html = content_file.read_text(encoding='utf-8')
    return render_template('index.html', content=Markup(content_html))


if __name__ == '__main__':
    app.run(debug=True, port=2222)
