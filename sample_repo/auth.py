from database import Database
from users import get_user
from utils import hash_password
from utils import generate_token


class Auth:

    def login(self):

        db = Database()

        db.connect()

        get_user()

        hash_password()

        generate_token()

        db.close()

    def logout(self):

        print("Logout")


def verify_password():

    hash_password()

    generate_token()


async def async_login():

    verify_password()