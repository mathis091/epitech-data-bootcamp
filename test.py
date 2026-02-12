import dotenv
import os

dotenv.load_dotenv(".env")
TOKEN = os.getenv("MY_TOKEN")


from task03 import groups_dict
print(groups_dict(str(TOKEN)))