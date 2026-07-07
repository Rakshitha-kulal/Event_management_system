from config import SCORE_WEIGHTS

def calculate_score(events):
    score = 0

    if events["no_face"]:
        score += SCORE_WEIGHTS["no_face"]

    if events["looking_away"]:
        score += SCORE_WEIGHTS["looking_away"]

    if events["phone_detected"]:
        score += SCORE_WEIGHTS["phone_detected"]

    if events["talking"]:
        score += SCORE_WEIGHTS["talking"]

    return score