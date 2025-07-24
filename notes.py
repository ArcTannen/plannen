import datetime


class Notes:
    def __init__(self):
        self.items = []

    def __getitem__(self, list_index):
        return self.items[list_index]

    def add_list(self, name="Notes"):
        self.items.append(NoteList(name))

    def edit_list(self, list_index, name):
        self.items[list_index].name = name

    def remove_list(self, list_index):
        self.items.pop(list_index)

    def add_note(self, list_index, title, text=""):
        self.items[list_index].add_note(title, text)
    
    def edit_note(self, list_index, note_index, title=None, text=None):
        self.items[list_index].edit_note(note_index, title, text)
    
    def remove_note(self, list_index, note_index):
        self.items[list_index].remove_note(note_index)
    
    def clear(self):
        self.items.clear()

    def load(self, data):
        for _note_list in data:
            note_list = NoteList(_note_list['name'], _note_list['datetime_created'])
            note_list.items = [
                NoteItem(item['title'], item['text'], item['datetime_created']) for item in _note_list['items']
            ]
            self.items.append(note_list)

    @property
    def data(self):
        return [note_list.data for note_list in self.items]

    # TEMP
    def print(self, show_header=True, show_names=True):
        if show_header:
            print("Notes")
        for item in self.items:
            item.print(show_names)


class NoteList:
    def __init__(self, name="Notes", datetime_created=None):
        self.name = name
        self.datetime_created = str(datetime.datetime.now()) if datetime_created is None else str(datetime_created)
        self.items = []

    def add_note(self, title, text=""):
        self.items.append(NoteItem(title, text))

    def edit_note(self, note_index, title=None, text=None):
        if title is not None:
            self.items[note_index].title = title
        if text is not None:
            self.items[note_index].text = text

    def remove_note(self, note_index):
        self.items.pop(note_index)

    def clear(self):
        self.items.clear()

    @property
    def data(self):
        data = self.__dict__
        data['items'] = [note.__dict__ for note in self.items]
        return data

    # TEMP
    def print(self, show_name=True):
        if show_name:
            print(self.name)
        for item in self.items:
            print(f"{item.title}  [{item.datetime_created}]\n{item.text}")


class NoteItem:
    def __init__(self, title="New Note", text="", datetime_created=None):
        self.title = title
        self.text = text
        self.datetime_created = str(datetime.datetime.now()) if datetime_created is None else str(datetime_created)
