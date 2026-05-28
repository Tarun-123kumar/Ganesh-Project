from flask import Flask, render_template

app = Flask(__name__)

videos = [
    {
        "title": "Python Full Course",
        "channel": "Code Academy",
        "views": "1M views",
        "thumbnail": "https://picsum.photos/400/200?1"
    },
    {
        "title": "Docker Tutorial",
        "channel": "DevOps World",
        "views": "500K views",
        "thumbnail": "https://picsum.photos/400/200?2"
    },
    {
        "title": "Kubernetes Tutorial",
        "channel": "Cloud Tech",
        "views": "750K views",
        "thumbnail": "https://picsum.photos/400/200?3"
    },
    {
        "title": "Flask Web Development",
        "channel": "Python Hub",
        "views": "250K views",
        "thumbnail": "https://picsum.photos/400/200?4"
    },
    {
        "title": "Linux Administration",
        "channel": "Linux Master",
        "views": "900K views",
        "thumbnail": "https://picsum.photos/400/200?5"
    }
]

@app.route('/')
def home():
    return render_template('index.html', videos=videos)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
