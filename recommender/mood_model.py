import numpy as np

FEATURES = ["valence", "energy", "danceability", "tempo", "acousticness"]

def build_mood_vector(selected_songs):
    """
    Takes a list of song dictionaries and returns the mean vector
    for mood features.
    """
    vectors = []

    for song in selected_songs:
        vectors.append([song[f] for f in FEATURES])

    return np.mean(vectors, axis=0)
