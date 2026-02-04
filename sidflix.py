from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "Sidflix API is running"})

@app.route("/api/movies")
def movies():
    return jsonify([
        {"id": 1, "title": "Movie 1", "url": "https://example.com/movie1.mp4"},
        {"id": 2, "title": "Movie 2", "url": "https://example.com/movie2.mp4"}
    ])

@app.route("/api/channels")
def channels():
    return jsonify([
        {"id": 1, "name": "Channel 1", "url": "https://example.com/live1.m3u8"},
        {"id": 2, "name": "Channel 2", "url": "https://example.com/live2.m3u8"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
