import requests

def groups_dict(token: str):
    url = "https://graph.microsoft.com/v1.0/me/transitiveMemberOf/microsoft.graph.group?$count=true"
    headers = {"Authorization": f"Bearer {token}", "ConsistencyLevel": "eventual"}
    
    groups = {}
    
    while url:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            
            for group in data.get("value", []):
                group_id = group.get("id")
                display_name = group.get("displayName")
                
                if group_id and display_name:
                    groups[group_id] = display_name
            
            url = data.get("@odata.nextLink")
        else:
            break
    
    return groups