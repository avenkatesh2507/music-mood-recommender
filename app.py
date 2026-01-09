from services.spotify_service import load_mock_songs
from recommender.mood_model import build_mood_vector
from recommender.similarity import rank_songs
from recommender.activity import filter_by_activity

def main():
    songs = load_mock_songs()
    print(f"\nLoaded {len(songs)} songs:")
    for s in songs:
        print(f"{s['id']} {s['name']}")

    print("\nAvailable Songs:")
    for i, song in enumerate(songs):
        print(f"{i+1}. {song['name']}")

    while True:
        print("\nPick EXACTLY 5 songs by number (comma-separated):")
        choices = input("> ")
        try:
            indices = [int(i.strip()) - 1 for i in choices.split(",")]
            if len(indices) != 5 or any(i < 0 or i >= len(songs) for i in indices):
                raise ValueError
            break
        except ValueError:
            print("❌ Invalid input. Please select exactly 5 valid song numbers.")

    selected_songs = [songs[i] for i in indices]

    print("\nChoose activity (studying / workout / sleep / chilling):")
    activity = input("> ").lower()

    while True:
        try:
            print("\nPlaylist duration (minutes):")
            duration_minutes = int(input("> "))
            if duration_minutes <= 0:
                raise ValueError
            break
        except ValueError:
            print("❌ Please enter a valid positive number.")

    mood_vector = build_mood_vector(selected_songs)
    filtered_songs = filter_by_activity(songs, activity)
    ranked = rank_songs(mood_vector, filtered_songs)

    playlist = []
    total_duration = 0
    limit = duration_minutes * 60 * 1000

    for _, song in ranked:
        if total_duration >= limit:
            break
        playlist.append(song)
        total_duration += song["duration_ms"]

    print("\n🎶 Generated Playlist:")
    for song in playlist:
        print("-", song["name"])

    print(f"\nTotal songs: {len(playlist)}, Approx. duration: {total_duration//60000} minutes")

if __name__ == "__main__":
    main()
