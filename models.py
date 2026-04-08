from pydantic import BaseModel
from typing import Optional, List, Dict

class Email(BaseModel):
    subject: str
    body: str
    label: str

class Observation(BaseModel):
    email: Optional[Email]
    remaining: int
    history: List[Dict]

class Action(BaseModel):
    action_type: str
    category: str

class Reward(BaseModel):
    score: float