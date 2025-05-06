import datetime
import calendar

import kivy
kivy.require('2.3.1')
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.properties import ObjectProperty
from kivy.core.window import Window


class LabelBG(Label):
    pass


class RoundedButton(Button):
    pass


class CalendarWeekday(LabelBG):
    pass


class CalendarDay(RoundedButton):
    pass


class CalendarView(Widget):
    header = ObjectProperty(None)
    weekdays = ObjectProperty(None)
    days = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        now = datetime.datetime.now()
        cal = calendar.Calendar(calendar.SUNDAY)

        self.header.text = f'{calendar.month_name[now.month]} {now.year}'

        for weekday in range(7):
            self.weekdays.add_widget(CalendarWeekday(text=calendar.day_name[weekday][:3]))

        for year, month, day, weekday in cal.itermonthdays4(now.year, now.month):
            color = (1, 1, 1, 1) if month == now.month else (90/255, 90/255, 90/255, 1)
            self.days.add_widget(CalendarDay(text=str(day), color=color))


class PlannenApp(App):
    def build(self):
        #Window.clearcolor = (1, 1, 1, 1)
        return CalendarView()


if __name__ == '__main__':
    PlannenApp().run()
