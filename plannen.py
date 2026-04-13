import json
from os.path import exists, join

from planner import Planner
from checklists import Checklists
from notes import Notes


data_dir = ''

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
    if not exists(data_fn()):
        return
    with open(data_fn()) as fd:
        data = json.load(fd)

    planner.load(data['planner'])
    checklists.load(data['checklists'])
    notes.load(data['notes'])

def save():
    with open(data_fn(), 'w') as fd:
        json.dump(data(), fd)

def data_fn():
    return join(data_dir, 'save.json')


if __name__ == '__main__':
    pass
