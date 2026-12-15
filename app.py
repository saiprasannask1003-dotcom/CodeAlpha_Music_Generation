
from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/download", methods=["GET"])
def download_music():
    music_folder = os.path.join(BASE_DIR, "generated_music")
    music_file = "ai_generated_music.mid"

    file_path = os.path.join(music_folder, music_file)

    if not os.path.exists(file_path):
        return "Music file not found!", 404

    return send_from_directory(
        music_folder,
        music_file,
        as_attachment=True
    )

if __name__ == "__main__":
    print("Registered Flask routes:")
    print(app.url_map)

    app.run(debug=True, port=5001)
