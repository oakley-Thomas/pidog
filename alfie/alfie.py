from pidog.pidog import Pidog
from pidog.llm import OpenAI
from pidog.action_flow import ActionFlow, ActionStatus, Posetures
from pidog.voice_assistant import VoiceAssistant
from secret import OPENAI_API_KEY
import time

class Alfie(VoiceAssistant):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.init_pidog()

    def init_pidog(self):
        try:
            self.dog = Pidog()
            self.action_flow = ActionFlow(self.dog)
            time.sleep(1)
        except Exception as e:
            raise RuntimeError(e)

    #-------------- Voice Assistant Events ---------------#
    def before_listen(self):
        self.action_flow.set_status(ActionStatus.STANDBY)
        self.dog.rgb_strip.set_mode('breath', 'cyan', 1)

    def before_think(self, text):
        self.dog.rgb_strip.set_mode('listen', 'yellow', 1)

    def before_say(self, text):
        self.dog.rgb_strip.set_mode('breath', 'pink', 1)
    
    def on_start(self):
        self.action_flow.start()
        self.dog.rgb_strip.close()
        self.action_flow.change_poseture(Posetures.SIT)

    def on_wake(self):
        if len(self.answer_on_wake) > 0:
            self.dog.rgb_strip.set_mode('breath', 'pink', 1)

    def on_heard(self, text):
        self.action_flow.set_status(ActionStatus.THINK)
    
    def on_finish_a_round(self):
        # wait actions done
        self.action_flow.wait_actions_done()
        # back to sit
        self.action_flow.change_poseture(Posetures.SIT)
        # close rgb strip
        self.dog.rgb_strip.close()
    #-------------- Voice Assistant Events ---------------#


    #-------------- Custom Functions ---------------------#
    # TODO: Using OpenAI's text to speech API, playback the input llm_response
    def respond(self, llm_response):
        raise NotImplementedError("respond() not implemented yet!")

    # TODO: Using the PiDog camera embedded in the nose, find a face from the camera stream and continuously update the head transform to track the face.
    def track_face(self):
        raise NotImplementedError("track_face() not implemented yet")
    #-------------- Custom Functions ---------------------#