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

    def __init__(self, month=None, year=None, dt=None, **kwargs):
        super().__init__(**kwargs)

        dt = dt if dt is not None else datetime.datetime.now()
        month = month if month is not None else dt.month
        year = year if year is not None else dt.year
        cal = calendar.Calendar(calendar.SUNDAY)

        self.header.text = f'{calendar.month_name[month]} {year}'

        for weekday in cal.iterweekdays():
            self.weekdays.add_widget(CalendarWeekday(text=calendar.day_name[weekday][:3]))

        for _year, _month, _day, _weekday in cal.itermonthdays4(year, month):
            color = (1, 1, 1, 1) if _month == month else (90/255, 90/255, 90/255, 1)
            self.days.add_widget(CalendarDay(text=str(_day), color=color))


class PlannenApp(App):
    def build(self):
        #Window.clearcolor = (1, 1, 1, 1)
        return CalendarView()


if __name__ == '__main__':
    PlannenApp().run()
