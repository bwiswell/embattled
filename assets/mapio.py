from os.path import dirname, realpath
import pickle

from ..datapacks import WorldData

SAVE_PATH = dirname(realpath(__file__)) + "//sectors//"

def get_filepath(name: str) -> str:
    return SAVE_PATH + name + ".pkl"

def load(name: str) -> WorldData:
    filepath = get_filepath(name)
    with open(filepath, 'rb') as file:
        return pickle.load(file)

def save(data: WorldData):
    filepath = get_filepath(data.name)
    with open(filepath, 'wb') as file:
        pickle.dump(data, file)
    print("Save succeeded")