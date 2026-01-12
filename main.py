from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from plyer import notification
from timer import StudyTimer

class StudyTimerApp(BoxLayout):

    def start_timer(self):
        study_minutes = int(self.ids.study_input.text)
        break_minutes = int(self.ids.break_input.text)
        self.timer = StudyTimer(study_minutes, break_minutes, self.update_timer, self.finish_timer)
        self.timer.start()

    def update_timer(self, seconds_left):
        minutes = seconds_left // 60
        seconds = seconds_left % 60
        self.ids.timer_label.text = f"{minutes:02d}:{seconds:02d}"

    def finish_timer(self, message):
        self.ids.timer_label.text = message
        notification.notify(title="Study Timer", message=message)

    def stop_timer(self):
        if hasattr(self, "timer"):
            self.timer.stop()
            self.ids.timer_label.text = "00:00"

class MainApp(App):
    def build(self):
        return StudyTimerApp()

if __name__ == "__main__":
    MainApp().run()
