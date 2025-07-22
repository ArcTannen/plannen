import datetime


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
            self.items[dt].append(PlannerItem(title, datetime_list, text, dt_created))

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
    def __init__(self, title, datetime_list, text="", datetime_created=None):
        self.title = title
        self.datetime_list = list(datetime_list)
        self.text = text
        self.datetime_created = datetime.datetime.now() if datetime_created is None else datetime_created

    def __str__(self):
        return str(self.__dict__)
