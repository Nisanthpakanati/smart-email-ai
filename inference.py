from env.environment import SmartEmailEnv
from env.models import Action

def run_inference(level="easy"):
    env = SmartEmailEnv(level=level)
    obs = env.reset()

    total_score = 0
    done = False

    while not done:
        if obs.email is None:
            break

        text = (obs.email.subject + obs.email.body).lower()

        if "refund" in text or "payment" in text:
            action = Action(action_type="reply", category="billing")

        elif "login" in text or "error" in text:
            action = Action(action_type="reply", category="technical")

        else:
            action = Action(action_type="ignore", category="other")

        obs, reward, done, _ = env.step(action)
        total_score += reward.score

    return total_score


if __name__ == "__main__":
    print("Easy:", run_inference("easy"))
    print("Medium:", run_inference("medium"))
    print("Hard:", run_inference("hard"))