from config import BASE_URL

LOGIN_PATH = "/login"
LOGOUT_PATH = LOGIN_PATH + "/logout"

LOGININFO_FIELD_CLASS = "logininfo"
USERNAME_FIELD_ID = "username"
PASSWORD_FIELD_ID = "password"
LOGIN_BUTTON_ID = "loginbtn"

def logged_in(page, timeout=None):
    logout_link = page.locator(f".{LOGININFO_FIELD_CLASS} a[href*=\"{LOGOUT_PATH}\"]")

    if timeout is None:
        return logout_link.count() > 0
    else:
        try:
            logout_link.first.wait_for(state="attached", timeout=timeout)
        except Exception as error:
            print(f"{type(error).__name__}: {error}")
        return True


def login(page, username, password):
    page.goto(BASE_URL + LOGIN_PATH)
    if logged_in(page):
        print("You are already logged in.")
    else:
        print("Logging you in...")
        page.locator("#" + USERNAME_FIELD_ID).fill(username)
        page.locator("#" + PASSWORD_FIELD_ID).fill(password)
        page.locator("#" + LOGIN_BUTTON_ID).click()
        if logged_in(page, timeout=5000):
            print("You are now logged in.")
        else:
            print("Couldn't log you in.")
            return False
    return True
