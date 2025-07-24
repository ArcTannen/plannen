import datetime


class Checklists:
    def __init__(self):
        self.items = []

    def __getitem__(self, list_index):
        return self.items[list_index]

    def add_list(self, name="Checklist"):
        self.items.append(Checklist(name))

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

    def load(self, data):
        for _checklist in data:
            checklist = Checklist(_checklist['name'], _checklist['datetime_created'])
            checklist.items = [
                ChecklistItem(item['text'], item['checked'], item['datetime_created'], item['datetime_checked']) for item in _checklist['items']
            ]
            self.items.append(checklist)

    @property
    def data(self):
        return [checklist.data for checklist in self.items]

    # TEMP
    def print(self, show_header=True, show_names=True):
        if show_header:
            print("Checklists")
        for item in self.items:
            item.print(show_names)


class Checklist:
    def __init__(self, name="Checklist", datetime_created=None):
        self.name = name
        self.datetime_created = str(datetime.datetime.now()) if datetime_created is None else str(datetime_created)
        self.items = []

    def add_item(self, text):
        self.items.append(ChecklistItem(text))

    def check_item(self, item_index):
        return self.items[item_index].check()

    def edit_item(self, item_index, text):
        self.items[item_index].text = text

    def remove_item(self, item_index):
        self.items.pop(item_index)

    def clear(self):
        self.items.clear()

    def item_checked(self, item_index):
        return self.items[item_index].checked

    @property
    def data(self):
        data = self.__dict__
        data['items'] = [item.__dict__ for item in self.items]
        return data

    # TEMP
    def print(self, show_name=True):
        if show_name:
            print(self.name)
        for item in self.items:
            x = 'X' if item.checked else ' '
            print(f"[{x}] {item.text}")


class ChecklistItem:
    def __init__(self, text, checked=False, datetime_created=None, datetime_checked=None):
        self.text = text
        self.checked = checked
        self.datetime_created = str(datetime.datetime.now()) if datetime_created is None else str(datetime_created)
        self.datetime_checked = str(datetime_checked)

    def check(self):
        self.checked = not self.checked
        if self.checked:
            self.datetime_checked = str(datetime.datetime.now())
        return self.checked
