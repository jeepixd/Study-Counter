from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from plyer import notification

from timer import StudyTimer


class StudyTimerApp(BoxLayout):
    timer = None

    # ---------- Controls ----------

    def start_timer(self):
        try:
            study_minutes = int(self.ids.study_input.text)
            break_minutes = int(self.ids.break_input.text)

            if study_minutes <= 0 or break_minutes <= 0:
                raise ValueError

        except ValueError:
            self.ids.timer_label.text = "Invalid input"
            return

        # Stop old timer if running
        if self.timer:
            self.timer.stop()

        self.timer = StudyTimer(
            study_minutes,
            break_minutes,
            update_callback=self.update_timer,
            finish_callback=self.finish_timer
        )
        self.timer.start()

    def stop_timer(self):
        if self.timer:
            self.timer.stop()
            self.timer = None

        self.ids.timer_label.text = "00:00"

    # ---------- Timer Callbacks (THREAD SAFE) ----------

    def update_timer(self, seconds_left, mode):
        Clock.schedule_once(
            lambda dt: self._update_ui(seconds_left, mode)
        )

    def _update_ui(self, seconds_left, mode):
        minutes = seconds_left // 60
        seconds = seconds_left % 60
        self.ids.timer_label.text = f"{minutes:02d}:{seconds:02d}"

    def finish_timer(self, message):
        Clock.schedule_once(
            lambda dt: self._finish_ui(message)
        )

    def _finish_ui(self, message):
        self.ids.timer_label.text = message

        try:
            notification.notify(
                title="Study Timer",
                message=message
            )
        except Exception:
            pass


class MainApp(App):
    def build(self):
        return StudyTimerApp()


if __name__ == "__main__":
    MainApp().run()

class MainApp(App):

    def build(self):
        self.root_widget = StudyTimerApp()
        return self.root_widget

    def on_stop(self):
        # Called when app is closing
        if self.root_widget.timer:
            self.root_widget.timer.stop()
