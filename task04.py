import requests

def my_teams(token: str):
    url = "https://graph.microsoft.com/v1.0/me/joinedTeams"
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        teams = []

        for team in data.get("value"):
            team = data.get("id")
            teams.append(team)
        return teams
    else:
        return response.status_code