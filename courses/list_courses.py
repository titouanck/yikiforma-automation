from config import BASE_URL

COURSES_PATH = "/my/courses.php"
COURSE_CARD_FIELD_CLASS = "course-card"

def list_courses(page):
    page.goto(BASE_URL + COURSES_PATH)

    title = page.locator(f".{COURSE_CARD_FIELD_CLASS} > a > div > span")

    try:
        title.first.wait_for(state="attached", timeout=5000)
        for locator in title.all():
            print(locator.inner_text())
    except Exception as error:
        print(f"{type(error).__name__}: {error}")
        return False
    
    return True
        