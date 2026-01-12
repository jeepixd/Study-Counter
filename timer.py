import time
from threading import Thread

class StudyTimer:
    def __init__(self, study_minutes, break_minutes, update_callback=None, finish_callback=None):
        self.study_time = study_minutes * 60
        self.break_time = break_minutes * 60
        self.update_callback = update_callback
        self.finish_callback = finish_callback
        self.running = False

    def start(self):
        self.running = True
        Thread(target=self.run_timer).start()

    def run_timer(self):
        # Study timer
        for t in range(self.study_time, -1, -1):
            if not self.running:
                break
            time.sleep(1)
            if self.update_callback:
                self.update_callback(t)
        if self.running and self.finish_callback:
            self.finish_callback("Study time done!")

        # Break timer
        if self.running:
            for t in range(self.break_time, -1, -1):
                if not self.running:
                    break
                time.sleep(1)
                if self.update_callback:
                    self.update_callback(t)
            if self.running and self.finish_callback:
                self.finish_callback("Break time done!")

    def stop(self):
        self.running = False
