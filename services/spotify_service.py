import csv
import os
def load_mock_songs(path=None):
    if path is None:
        path = os.path.join(os.path.dirname(__file__), "..", "data", "songs_mock.csv")
    songs=[]
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # convert all numeric fields to float except id and name
            song = {k: float(v) if k not in ["id", "name"] else (int(v) if k=="id" else v) for k,v in row.items()}
            songs.append(song)
    return songs