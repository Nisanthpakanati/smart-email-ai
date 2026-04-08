def grade(action, email_data):
    correct = email_data["label"]

    score = 0.0

    # category correctness
    if action.category == correct:
        score += 0.6

    # action correctness
    if correct == "spam" and action.action_type == "ignore":
        score += 0.4
    elif correct != "spam" and action.action_type == "reply":
        score += 0.4

    return score