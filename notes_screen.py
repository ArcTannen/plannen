from kivy.uix.screenmanager import Screen
#from kivy.uix.widget import Widget
from kivy.properties import ListProperty, AliasProperty


class Notes(Screen):
    data = ListProperty()

    def add_list(self):
        self.notes.add_list()
        index = len(self.notes.items) - 1
        print(f'[+] len: {len(self.notes.items)}, idx: {index}')
        #self.edit_list(index)

    def _get_data_for_widgets(self):
        return [{
            'list_index': index,
            'list_name': notelist['name'],
            'dt_created': notelist['dt_created']} 
            for index, notelist in enumerate(self.data)]

    data_for_widgets = AliasProperty(_get_data_for_widgets, bind=['data'])
