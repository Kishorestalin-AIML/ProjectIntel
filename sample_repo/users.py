from database import Database


def get_user():

    db = Database()

    db.connect()

    return "Kishore"


def create_user():

    db = Database()

    db.connect()

    db.execute()

    db.close()


def unused_user_function():

    print("Unused")