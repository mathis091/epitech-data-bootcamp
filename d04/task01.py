import requests

def my_mail(token: str):
    url = "https://graph.microsoft.com/v1.0/me"
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        if data.get("mail") is not None:
            return data.get("mail")
        else:
            return data.get("userPrincipalName")