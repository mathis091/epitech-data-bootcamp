import dotenv
import os

dotenv.load_dotenv(".env")
TOKEN = os.getenv("MY_TOKEN")


from task01 import my_mail
print(my_mail(str(TOKEN)))