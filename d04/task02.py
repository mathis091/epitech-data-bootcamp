import requests

def groups_count(token: str):
    url = "https://graph.microsoft.com/v1.0/me/transitiveMemberOf/microsoft.graph.group?$count=true"
    headers = {"Authorization": f"Bearer {token}", "ConsistencyLevel": "eventual"}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        
        count = len(data.get("value", []))
        return count
