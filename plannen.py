import datetime
import json
from os.path import exists, join


_data_dir = ''

#planner = Planner()
#checklists = Checklists()
#notes = Notes()


class Planner:
    def __init__(self):
        self.items = {}

    def __str__(self):
        return str(self.items)

    def add(self, title, datetime_list, text=""):
        dt_created = datetime.datetime.now()
        for dt in datetime_list:
            if dt not in self.items:
                self.items[dt] = []
            index = len(self.items[dt])
            self.items[dt].append(PlannerItem(index, title, datetime_list, text, dt_created))

    def edit(self, dt, index, title=None, text=None):
        if title is not None:
            self.items[dt][index].title = title
        if text is not None:
            self.items[dt][index].text = text

    def remove(self, dt, index):
        item = self.items[dt][index]
        dt_list = item.datetime_list
        dt_list.remove(dt)
        # Remove references to this dt from other items. (Surely there's a better way to do this.)
        for d in dt_list:
            for _item in self.items[d]:
                if _item.datetime_created == item.datetime_created:
                    _item.datetime_list = dt_list
        # Remove item from planner
        self.items[dt].pop(index)
        for i in range(index, len(self.items[dt])):
            self.items[dt][i].index = i

    def clear(self):
        self.items.clear()

    def print(self, show_name=True):
        if show_name:
            print("Planner")
        for dt, item in self.items.items():
            print(dt)
            for i in item:
                print(f"{i.title}: {i.text}")
            print()


class PlannerItem:
    def __init__(self, index, title, datetime_list, text="", datetime_created=None):
        self.index = index
        self.title = title
        self.datetime_list = list(datetime_list)
        self.text = text
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created

    def __str__(self):
        return str(self.__dict__)


class Checklists:
    def __init__(self):
        self.items = []

    def __getitem__(self, index):
        return self.items[index]

    def __str__(self):
        return str(self.items)

    def add(self, name="Checklist", datetime_created=None):
        self.items.append(Checklist(name, datetime_created))

    def edit(self, index, name):
        self.items[index].name = name

    def remove(self, index):
        self.items.pop(index)

    def clear(self):
        self.items.clear()

    def print(self, show_header=True, show_names=True):
        if show_header:
            print("Checklists")
        for item in self.items:
            item.print(show_names)


class Checklist:
    def __init__(self, name="Checklist", datetime_created=None):
        self.name = name
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created
        self.items = []

    def __str__(self):
        return str(self.__dict__)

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
        return str(self.__dict__)

    def check(self):
        self.checked = not self.checked
        if self.checked:
            self.datetime_checked = datetime.datetime.now()
        return self.checked


class Notes:
    def __init__(self):
        self.items = []

    def __getitem__(self, index):
        return self.items[index]

    def __str__(self):
        return str(self.items)

    def add(self, name="Notes", datetime_created=None):
        self.items.append(NoteList(name, datetime_created))

    def edit(self, index, name):
        self.items[index].name = name

    def remove(self, index):
        self.items.pop(index)

    def clear(self):
        self.items.clear()

    def print(self, show_header=True, show_names=True):
        if show_header:
            print("Notes")
        for item in self.items:
            item.print(show_names)


class NoteList:
    def __init__(self, name="Notes", datetime_created=None):
        self.name = name
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created
        self.items = []

    def __str__(self):
        return str(self.__dict__)

    def add(self, title, text=""):
        index = len(self.items)
        self.items.append(NoteItem(index, title, text))

    def edit(self, index, title=None, text=None):
        if title is not None:
            self.items[index].title = title
        if text is not None:
            self.items[index].text = text

    def remove(self, index):
        self.items.pop(index)
        for i in range(index, len(self.items)):
            self.items[i].index = i

    def clear(self):
        self.items.clear()

    def print(self, show_name=True):
        if show_name:
            print(self.name)
        for item in self.items:
            print(f"{item.title}  [{item.datetime_created}]\n{item.text}")


class NoteItem:
    def __init__(self, index, title="New Note", text="", datetime_created=None):
        self.index = index
        self.title = title
        self.text = text
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created

    def __str__(self):
        return str(self.__dict__)


if __name__ == '__main__':
    pass
    #load()

    ## Checklist Test
    #todo = Checklist("Todo")
    #todo.add("Code Plannen")
    #todo.add("Test Plannen")

    #todo.print()
    #print()

    #todo.check(0)
    #if todo.check(1):
    #    print(todo, '\n')

    #todo.edit(0, "CODE PLANNEN!")

    #todo.print()
    #print()

    #todo.remove(0)
    #print(todo, '\n')


    ## Notes Test
    #notes = NoteList("Notes")
    #notes.add("Note 1", "This is a test note.")
    #notes.add("New Note", "Here is another new test note.")

    #notes.edit(0, "Note One")

    #notes.edit(0, text="This is an edited test note.")

    #notes.print()
    #print()

    #notes.edit(0, "Note 1", "This is the original test note.")

    #notes.remove(0)
    #print(notes)
