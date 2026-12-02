import pymongo
import jsonpickle
import json
from ItterativeMapElits import evolve as itterative_evolve
from ItterativeMapElits import EliteGrid
from LogicPuzzles import Category, Puzzle
from bson.objectid import ObjectId
from copy import deepcopy
import uuid

myclient = pymongo.MongoClient("mongodb://localhost:27017/")

mydb = myclient["tacticsDatabase"]
userDB = mydb["users"]
survey_db = mydb["surveys"]
gameplay_db = mydb["gameplays"]
event_db = mydb["events"]


def add_subject(user_id, mode):
    user_template = {
        "user_id": user_id,
        "mode": mode,
    }
    u = userDB.insert_one(user_template)
    return u


def add_game_play_instance(user, start_time):
    gameplay_template = {
        "userId": user,
        "startTime": start_time,
    }
    i = gameplay_db.insert_one(gameplay_template)
    return i


def add_event(gameplayId, event):

    event["gameplayId"] = gameplayId
    e = event_db.insert_one(event)
    return e


def merge_dicts(di1, di2):
    new_di = {}

    for key in di1:
        if key in di2:
            if (
                isinstance(di1[key], list)
                or isinstance(di1[key], str)
                or isinstance(di1[key], int)
            ):
                new_di[key] = di1[key]
            elif isinstance(di1[key], dict) and isinstance(di2[key], dict):
                new_di[key] = merge_dicts(di1[key], di2[key])
            else:
                print("Something is wrong here")
                print(di1)
                print(di1[key])
        else:
            new_di[key] = di1[key]

    for key in di2:
        if not key in di1:
            new_di[key] = di2[key]

    return new_di
