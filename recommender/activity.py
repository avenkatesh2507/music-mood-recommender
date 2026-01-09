ACTIVITY_RULES = {
    "studying": (0.2, 0.6),
    "workout": (0.7, 1.0),
    "sleep": (0.0, 0.3),
    "chilling": (0.3, 0.5)
}

def filter_by_activity(songs, activity):
    min_e, max_e = ACTIVITY_RULES.get(activity, (0.0, 1.0))
    return [s for s in songs if min_e <= s["energy"] <= max_e]
