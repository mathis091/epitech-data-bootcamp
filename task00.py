import json

def load_json(filepath):
    with open(filepath, 'r') as file:
        data = json.load(file)
        json_str = json.dumps(data)
        print(json_str[:100])
        return data