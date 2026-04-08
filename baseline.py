from env.environment import SmartEmailEnv
from env.models import Action

def run(level):
    env = SmartEmailEnv(level)
    obs = env.reset()

    total = 0
    count = 0

    while True:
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

        total += reward.score
        count += 1

        if done:
            break

    return total / count


for level in ["easy", "medium", "hard"]:
    print(level, run(level))