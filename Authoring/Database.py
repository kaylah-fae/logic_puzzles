import pymongo
from bson.objectid import ObjectId
from copy import deepcopy
import uuid

myclient = pymongo.MongoClient("mongodb://localhost:27017/")

mydb = myclient["tacticsDatabase"]
user_db = mydb["users"]
gameplay_db = mydb["gameplays"]
puzzle_db = mydb["puzzles"]
event_db = mydb["events"]
counter_db = mydb["counters"]

idx = "idx"

if idx not in event_db.index_information():
    event_db.create_index(idx, unique=True)


def idx(db_name):
    ret = counter_db.find_one_and_update(
        {"_id": db_name},
        {"$inc": {"idx": 1}},
        return_document=pymongo.ReturnDocument.AFTER,
        upsert=True,
    )

    return ret["idx"]


def add_subject(user_id, mode):
    user_template = {
        "userId": user_id,
        "mode": mode,
    }
    result = user_db.insert_one(user_template)
    if not result.acknowledged:
        return False, -1

    user_template = deepcopy(user_template)
    user_template["db_id"] = str(result.inserted_id)
    del user_template["_id"]
    return True, user_template


def add_game_play_instance(user, pid, start_time):
    gameplay_template = {
        "userId": user,
        "pid": pid,
        "startTime": start_time,
    }
    result = gameplay_db.insert_one(gameplay_template)
    if not result.acknowledged:
        return False, -1
    gameplay_template = deepcopy(gameplay_template)
    gameplay_template["db_id"] = str(result.inserted_id)
    del gameplay_template["_id"]
    return True, gameplay_template


def add_puzzle(puzzle):
    result = puzzle_db.insert_one(puzzle)

    if not result.acknowledged:
        return False, -1
    puzzle = deepcopy(puzzle)
    puzzle["db_id"] = str(result.inserted_id)
    del puzzle["_id"]
    return True, puzzle


def add_event(userId, gameplayId, time, event):
    full_event = {
        "userId": userId,
        "gameplayId": gameplayId,
        "time": time,
        "event": event,
        "idx": idx("events"),
    }
    result = event_db.insert_one(full_event)
    if not result.acknowledged:
        return False, -1
    full_event = deepcopy(full_event)
    full_event["db_id"] = str(result.inserted_id)
    del full_event["_id"]
    return True, full_event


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
