import json

def load_json(filepath):
    with open(filepath, 'r') as file:
        text = file.read()
        print(text[:100])
        
        data = json.loads(text)
        return data