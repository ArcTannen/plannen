import kivy
kivy.require('2.3.1')

from kivy.app import App
from kivy.uix.widget import Widget


class CalendarView(Widget):
    pass


class PlannenApp(App):
    def build(self):
        return CalendarView()


if __name__ == '__main__':
    PlannenApp().run()
