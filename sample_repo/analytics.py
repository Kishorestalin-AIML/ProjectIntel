from users import get_user
from database import Database


def generate_report():

    db = Database()

    db.connect()

    get_user()

    db.execute()

    db.close()