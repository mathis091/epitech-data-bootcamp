import dotenv
import os

dotenv.load_dotenv(".env")
TOKEN = os.getenv("MY_TOKEN")


from task00 import test_connection
print(test_connection(str(TOKEN)))