import dotenv
import os

dotenv.load_dotenv(".env")
TOKEN = os.getenv("MY_TOKEN")


from task02 import groups_count
print(groups_count(str(TOKEN)))