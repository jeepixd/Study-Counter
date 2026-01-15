import time
from threading import Thread, Event


class StudyTimer:
    def __init__(self, study_minutes, break_minutes,
                 update_callback=None, finish_callback=None):

        self.study_seconds = study_minutes * 60
        self.break_seconds = break_minutes * 60

        self.update_callback = update_callback
        self.finish_callback = finish_callback

        self._stop_event = Event()
        self._thread = None

    # ---------- Public Controls ----------

    def start(self):
        if self._thread and self._thread.is_alive():
            return  # already running

        self._stop_event.clear()
        self._thread = Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop_event.set()

    # ---------- Internal Logic ----------

    def _run(self):
        if not self._countdown(self.study_seconds, "Study"):
            return

        if self.finish_callback:
            self.finish_callback("Study time done!")

        if not self._countdown(self.break_seconds, "Break"):
            return

        if self.finish_callback:
            self.finish_callback("Break time done!")

    def _countdown(self, seconds, mode):
        for remaining in range(seconds, -1, -1):
            if self._stop_event.is_set():
                return False

            if self.update_callback:
                self.update_callback(remaining, mode)

            # responsive sleep (allows clean app close)
            for _ in range(10):
                if self._stop_event.is_set():
                    return False
                time.sleep(0.1)

        return True
