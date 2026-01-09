from services.spotify_service import load_mock_songs
from recommender.mood_model import build_mood_vector
from recommender.similarity import rank_songs
from recommender.activity import filter_by_activity

def main():
    songs= load_mock_songs()
    print("\nAvailable Songs:")
    for i, song in enumerate(songs):
        print(f"{i+1}.{song['name']}")
        print("\nPick Exactly by number (comma-seperated: )")
        choices= input(">")
        indices=[int(i.strip())-1 for i in choices.split(",")]
        if len(indices)!= 5:
            print("X You must select exactly 5 songs.")
            return
        selected_songs= [songs[i] for i in indices]
        print("\nChoose activity (studying/ workout/ sleep/ chilling)")
        activity= input("> ").lower()

        print("\nPlaylist duration (minutes):")
        duration_minutes= int(input("> "))
        mood_vector= build_mood_vector(selected_songs)
        filtered= filter_by_activity(songs, activity)
        ranked= rank_songs(mood_vector, filtered)
        playlist=[]
        total=0
        limit= duration_minutes*60*1000
        for _, song in ranked:
            if total>= limit:
                break
            playlist.append(song)
            total+=song("duration_ms")
        print("\nGenerated Playlist:")
        for song in playlist:
            print("-", song["name"])
if __name__== "__main__":
    main()