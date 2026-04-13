import kivy
kivy.require('2.3.1')
from kivy.app import App
from kivy.properties import ObjectProperty

import plannen
import planner_screen, checklists_screen, notes_screen


class PlannenApp(App):
    from plannen import planner, checklists, notes

    def build(self):
        self.sm = self.root.ids.sm
        self.dashboard_screen = self.sm.get_screen('dashboard')
        self.planner_screen = self.sm.get_screen('planner')
        self.checklists_screen = self.sm.get_screen('checklists')
        self.notes_screen = self.sm.get_screen('notes')

        plannen.data_dir = self.user_data_dir
        self.load()
        self.planner_screen.planner = self.planner
        self.checklists_screen.checklists = self.checklists
        self.notes_screen.notes = self.notes
        self.notes.add_list()
        print('len:', len(self.notes.items), f'idx: {len(self.notes.items) - 1}')

    def load(self):
        plannen.load()

    def go_screen(self, screen):
        if self.sm.has_screen(screen.name):
            self.sm.remove_widget(self.sm.get_screen(screen.name))
        self.sm.add_widget(screen)
        self.sm.current = screen.name


if __name__ == '__main__':
    PlannenApp().run()
