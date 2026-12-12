import dotenv
import os

dotenv.load_dotenv(".env")
TOKEN = os.getenv("MY_TOKEN")

    
from task04 import my_teams
print(my_teams(str(TOKEN)))