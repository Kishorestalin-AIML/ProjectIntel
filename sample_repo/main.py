from auth import Auth
from auth import verify_password
from analytics import generate_report


def main():

    auth = Auth()

    auth.login()

    verify_password()

    generate_report()


if __name__ == "__main__":
    main()