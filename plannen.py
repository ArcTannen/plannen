import datetime
import json
from os.path import exists, join


class Checklist:
    def __init__(self, name="Checklist", datetime_created=None):
        self.name = name
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created
        self.items = list()

    def __str__(self):
        _str = ""
        for item in self.items:
            if _str:
                _str += '\n'
            _str += str(item)
        return f"{self.name}\n{_str}"

    def add(self, text):
        index = len(self.items)
        self.items.append(ChecklistItem(index, text))

    def edit(self, index, text):
        self.items[index].text = text

    def remove(self, index):
        self.items.pop(index)
        for i in range(index, len(self.items)):
            self.items[i].index = i

    def clear(self):
        self.items.clear()

    def check(self, index):
        return self.items[index].check()

    def checked(self, index):
        return self.items[index].checked

    def print(self, show_name=True):
        if show_name:
            print(self.name)
        for item in self.items:
            x = 'X' if item.checked else ' '
            print(f"[{x}] {item.text}")


class ChecklistItem:
    def __init__(self, index, text, checked=False, datetime_created=None, datetime_checked=None):
        self.index = index
        self.text = text
        self.checked = checked
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created
        self.datetime_checked = datetime_checked

    def __str__(self):
        return f"{self.text}\t[{str(self.checked)[:1]}] ({self.index})"

    def check(self):
        self.checked = not self.checked
        return self.checked


class Notes:
    def __init__(self):
        self.items = list()

    def __str__(self):
        _str = ""
        for item in self.items:
            if _str:
                _str += '\n'
            _str += str(item)
        return f"Notes\n{_str}"

    def add(self, title, text):
        index = len(self.items)
        self.items.append(NoteItem(index, title, text))

    def edit(self, index, title=None, text=None):
        if not title is None:
            self.items[index].title = title
        if not text is None:
            self.items[index].text = text

    def remove(self, index):
        self.items.pop(index)
        for i in range(index, len(self.items)):
            self.items[i].index = i

    def clear(self):
        self.items.clear()


    def print(self, show_name=True):
        if show_name:
            print("Notes")
        for item in self.items:
            print(f"{item.title}  [{item.datetime_created}]\n{item.text}")


class NoteItem:
    def __init__(self, index, title="New Note", text="", datetime_created=None):
        self.index = index
        self.title = title
        self.text = text
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created

    def __str__(self):
        return f"{self.index}: {self.title}\n{self.text}\n{self.datetime_created}"


if __name__ == '__main__':
    # Checklist Test
    todo = Checklist("Todo")
    todo.add("Code Plannen")
    todo.add("Test Plannen")

    todo.print()
    print()

    todo.check(0)
    if todo.check(1):
        print(todo, '\n')

    todo.edit(0, "CODE PLANNEN!")

    todo.print()
    print()

    todo.remove(0)
    print(todo, '\n')


    # Notes Test
    notes = Notes()
    notes.add("Note 1", "This is a test note.")
    notes.add("New Note", "Here is another new test note.")

    notes.edit(0, "Note One")

    notes.edit(0, text="This is an edited test note.")

    notes.print()
    print()

    notes.edit(0, "Note 1", "This is the original test note.")

    notes.remove(0)
    print(notes)
