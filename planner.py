import datetime


class Planner:
    def __init__(self):
        self.items = {}

    def add_plan(self, title, datetime_list, text=""):
        dt_created = datetime.datetime.now()
        for dt in map(str, datetime_list):
            if dt not in self.items:
                self.items[dt] = []
            self.items[dt].append(PlannerItem(title, datetime_list, text, dt_created))

    def edit_plan(self, plan_dt, plan_index, title=None, text=None):
        # TODO: Only edits item at plan_dt, need option to propagate to same item at other dt's
        plan_dt = str(plan_dt)
        if title is not None:
            self.items[plan_dt][plan_index].title = title
        if text is not None:
            self.items[plan_dt][plan_index].text = text

    def remove_plan(self, plan_dt, plan_index):
        # TODO: Only removes item at plan_dt, need option to remove same item at other dt's
        plan_dt = str(plan_dt)
        item = self.items[plan_dt][plan_index]
        dt_list = item.datetime_list
        dt_list.remove(plan_dt)
        # Remove references to this dt from other items. (Surely there's a better way to do this.)
        for dt in dt_list:
            for _item in self.items[dt]:
                if _item.datetime_created == item.datetime_created:
                    _item.datetime_list = dt_list
        # Remove item from planner
        self.items[plan_dt].pop(plan_index)

    def clear(self):
        self.items.clear()

    def load(self, data):
        for dt in data:
            self.items[dt] = [
                PlannerItem(plan['title'], plan['datetime_list'], plan['text'], plan['datetime_created']) for plan in data[dt]
            ]

    @property
    def data(self):
        return {dt: [plan.__dict__ for plan in self.items[dt]] for dt in self.items}

    # TEMP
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
        self.datetime_list = [str(dt) for dt in datetime_list]  # alt: list(datetime_list)
        self.text = text
        self.datetime_created = str(datetime.datetime.now()) if datetime_created is None else str(datetime_created)
