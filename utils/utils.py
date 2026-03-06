import json


def write_to_file(filename, user_id, user_data):
    id_ = str(user_id)

    with open(filename) as f:
        data = json.load(f)

    if id_ not in data["users"]:
        data["users"][id_] = {}

    data["users"][id_] = user_data

    with open(filename, "w") as f:
        json.dump(data, f, indent=4,ensure_ascii=False)
