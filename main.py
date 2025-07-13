import datetime
import calendar

import kivy
kivy.require('2.3.1')
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.properties import StringProperty, NumericProperty, \
                            ListProperty, ObjectProperty, AliasProperty
#from kivy.core.window import Window


class CalendarView(Widget):
    header = StringProperty()
    weekdays = ObjectProperty()
    month = NumericProperty()
    year = NumericProperty()
    days = ListProperty()

    first_day = calendar.SUNDAY
    cal = calendar.Calendar(first_day)

    def __init__(self, month=None, year=None, dt=None, **kwargs):
        super().__init__(**kwargs)

        dt = dt if dt is not None else datetime.datetime.now()
        month = month if month is not None else dt.month
        year = year if year is not None else dt.year
        self.month = month
        self.year = year

        self.set_header()
        self.set_weekdays()
        self.set_days()

    def set_header(self, text=None):
        self.header = text if text is not None else f'{calendar.month_name[self.month]} {self.year}'

    def set_weekdays(self):
        for weekday in self.cal.iterweekdays():
            self.weekdays.add_widget(Label(text=calendar.day_name[weekday][:3]))

    def set_days(self):
        self.days = self.cal.itermonthdays4(self.year, self.month)

    def _get_days_for_widgets(self):
        return [{
            'text': str(day),
            'disabled': month != self.month}
            for year, month, day, weekday in self.days]

    days_for_widgets = AliasProperty(_get_days_for_widgets, bind=['days'])


class NotesView(Widget):
    pass


class ChecklistView(Widget):
    pass


class PlannenApp(App):
    def build(self):
        #Window.clearcolor = (1, 1, 1, 1)
        #return CalendarView()
        #return NotesView()
        return ChecklistView()


if __name__ == '__main__':
    PlannenApp().run()
