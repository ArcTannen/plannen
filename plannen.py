import json
from os.path import exists, join

from planner import Planner
from checklists import Checklists
from notes import Notes


_data_dir = ''
_data_fn = 'save.json'  # TEMP

planner = Planner()
checklists = Checklists()
notes = Notes()


def data():
    return {
        'planner': planner.data,
        'checklists': checklists.data,
        'notes': notes.data
    }

def load():
    if not exists(_data_fn):
        return
    with open(_data_fn) as fd:
        data = json.load(fd)

    planner.load(data['planner'])
    checklists.load(data['checklists'])
    notes.load(data['notes'])

def save():
    with open(_data_fn, 'w') as fd:
        json.dump(data(), fd)


if __name__ == '__main__':
    pass
