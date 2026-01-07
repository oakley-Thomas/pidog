from pidog.pidog import Pidog
from pidog.action_flow import ActionFlow, ActionStatus, Posetures
import time

class Alfie():
    def __init__(self):
        self.init_pidog()

def init_pidog(self):
    try:
        self.dog = Pidog()
        self.action_flow = ActionFlow(self.dog)
        time.sleep(1)
    except Exception as e:
        raise RuntimeError(e)