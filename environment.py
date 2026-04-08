from env.tasks import load_task
from env.models import Observation, Email, Reward
from env.grader import grade


class SmartEmailEnv:

    def __init__(self, level="easy"):
        self.level = level

    def reset(self):
        self.data = load_task(self.level)
        self.index = 0
        self.done = False
        self.history = []
        return self._get_obs()

    def _get_obs(self):
        if self.index >= len(self.data):
            return Observation(email=None, remaining=0, history=self.history)

        return Observation(
            email=Email(**self.data[self.index]),
            remaining=len(self.data) - self.index,
            history=self.history
        )

    def step(self, action):

        email_data = self.data[self.index]

        score = grade(action, email_data)

        # penalty for ignoring
        if action.action_type == "ignore":
            score -= 0.1

        # store history
        self.history.append({
            "email": email_data,
            "action": action.dict(),
            "score": score
        })

        self.index += 1
        self.done = self.index >= len(self.data)

        obs = self._get_obs()

        return obs, Reward(score=score), self.done, {}

    def state(self):
        return {"index": self.index}