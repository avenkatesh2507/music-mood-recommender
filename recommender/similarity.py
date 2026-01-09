from sklearn.metrics.pairwise import cosine_similarity

def rank_songs(mood_vector, songs):
    ranked = []
    for song in songs:
        song_vector = [
            song["valence"],
            song["energy"],
            song["danceability"],
            song["tempo"],
            song["acousticness"]
        ]
        similarity = cosine_similarity([mood_vector], [song_vector])[0][0]
        ranked.append((similarity, song))
    ranked.sort(reverse=True, key=lambda x: x[0])
    return ranked
