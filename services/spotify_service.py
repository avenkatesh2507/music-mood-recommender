import csv
import os

def load_mock_songs():

    csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "songs_mock.csv")
    csv_path = os.path.abspath(csv_path)

    songs = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            
            song = {k: float(v) if k not in ["id", "name"] else (int(v) if k=="id" else v) for k, v in row.items()}
            songs.append(song)
    return songs
