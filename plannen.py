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

    def add_plan(self, title, datetime_list, text=""):
        dt_created = datetime.datetime.now()
        for dt in datetime_list:
            if dt not in self.items:
                self.items[dt] = []
            index = len(self.items[dt])
            self.items[dt].append(PlannerItem(index, title, datetime_list, text, dt_created))

    def edit_plan(self, plan_dt, plan_index, title=None, text=None):
        # TODO: Only edits item at plan_dt, need option to propagate to same item at other dt's
        if title is not None:
            self.items[plan_dt][plan_index].title = title
        if text is not None:
            self.items[plan_dt][plan_index].text = text

    def remove_plan(self, plan_dt, plan_index):
        # TODO: Only removes item at plan_dt, need option to remove same item at other dt's
        item = self.items[plan_dt][plan_index]
        dt_list = item.datetime_list
        dt_list.remove(plan_dt)
        # Remove references to this dt from other items. (Surely there's a better way to do this.)
        for d in dt_list:
            for _item in self.items[d]:
                if _item.datetime_created == item.datetime_created:
                    _item.datetime_list = dt_list
        # Remove item from planner
        self.items[plan_dt].pop(plan_index)
        for i in range(plan_index, len(self.items[plan_dt])):
            self.items[plan_dt][i].index = i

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

    def __getitem__(self, list_index):
        return self.items[list_index]

    def __str__(self):
        return str(self.items)

    def add_list(self, name="Checklist", datetime_created=None):
        self.items.append(Checklist(name, datetime_created))

    def edit_list(self, list_index, name):
        self.items[list_index].name = name

    def remove_list(self, list_index):
        self.items.pop(list_index)

    def add_item(self, list_index, text):
        self.items[list_index].add_item(text)

    def check_item(self, list_index, item_index):
        return self.items[list_index].check_item(item_index)

    def edit_item(self, list_index, item_index, text):
        self.items[list_index].edit_item(item_index, text)

    def remove_item(self, list_index, item_index):
        self.items[list_index].remove_item(item_index)

    def item_checked(self, list_index, item_index):
        return self.items[list_index].item_checked(item_index)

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

    def add_item(self, text):
        index = len(self.items)
        self.items.append(ChecklistItem(index, text))

    def check_item(self, item_index):
        return self.items[item_index].check()

    def edit_item(self, item_index, text):
        self.items[item_index].text = text

    def remove_item(self, item_index):
        self.items.pop(item_index)
        for i in range(item_index, len(self.items)):
            self.items[i].index = i

    def clear(self):
        self.items.clear()

    def item_checked(self, item_index):
        return self.items[item_index].checked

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
        # New users start with a default Notes list
        self.add_list()

    def __getitem__(self, list_index):
        return self.items[list_index]

    def __str__(self):
        return str(self.items)

    def add_list(self, name="Notes", datetime_created=None):
        self.items.append(NoteList(name, datetime_created))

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

    def add_note(self, title, text=""):
        index = len(self.items)
        self.items.append(NoteItem(index, title, text))

    def edit_note(self, note_index, title=None, text=None):
        if title is not None:
            self.items[note_index].title = title
        if text is not None:
            self.items[note_index].text = text

    def remove_note(self, note_index):
        self.items.pop(note_index)
        for i in range(note_index, len(self.items)):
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
