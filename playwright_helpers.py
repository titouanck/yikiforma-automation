from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

# CHECK IF AN HTML ELEMENT IS ON THE PAGE.
def appears_within(element, timeout=None):
    if timeout is None:
        return element.count() > 0
    try:
        element.first.wait_for(state="attached", timeout=timeout)
    except PlaywrightTimeoutError as error:
        return False
    except Exception as error:
        print(f"{type(error).__name__}: {error}")
        return False
    return True
