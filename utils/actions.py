import time
import random
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions import interaction

#Click element: Wait for 10 seconds until element is clickable, then click it
def click_element(driver, locator_type, locator_value, timeout=10):
    try:
        # CHANGE THIS: Use 'presence' instead of 'clickable'
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((locator_type, locator_value))
        )
        element.click()
    except Exception as e:
        print(f"Error clicking {locator_value}: {e}")


#Find element like textbox and input fields, then send keys to it
def enter_text(driver, by, locator, text, timeout=10):
    try:
        # 1. Wait and Find
        el = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, locator))
        )
        
        # 2. Click to focus (Crucial for PIN fields)
        el.click()
        
        # 3. Try to Clear (Ignore errors if it's not clearable)
        try:
            el.clear()
        except:
            pass

        # 4. Try Standard Typing
        el.send_keys(text)
    except Exception as e:
        print(f"Standard input failed, trying ADB Keyboard... ({e})")
        #if fail switch to use ADB keyboard
        try:
            driver.execute_script("mobile: type", {"text": text})
            print(f"Entered text via ADB: {text}")
        except Exception as adb_error:
            print(f"Critical Error: Could not enter text. {adb_error}")
            raise adb_error


#Check if there is a password keypad displayed, if yes, enter the password, if not then skip
def enter_password_if_displayed(driver, wait, digits=["6","2","7","8"]):
    try:
        # Try to find the first digit with a short timeout (1 seconds)
        el3 = WebDriverWait(driver, 1).until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, digits[0]))
        )
        # If found, click all digits in order
        for digit in digits:
            el = wait.until(
                EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, digit))
            )
            el.click()
        print("Password entered")
    except TimeoutException:
        # Keypad not visible, skip
        print("Password keypad not displayed, skipping")


#Check and wait till Home button is clickable, then click it
def click_home_button(driver):
    try:
        # Custom wait logic: Wait until at least 2 images exist
        WebDriverWait(driver, 10).until(
            lambda d: len(d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")) >= 2
        )
        
        images = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
        if len(images) >= 2:
            images[-2].click()
            print("Clicked Home Button")
        else:
            print("Error: Could not find Home button images")
            
    except TimeoutException:
        print("Error: Timed out waiting for Home button")


#Check and wait until there is more or equal to 2 images, then click the middle navigation button
def click_nav_middle(driver):
    try:
        # Wait for the navigation bar to likely be loaded (Wait for at least 2 images)
        WebDriverWait(driver, 10).until(
            lambda d: len(d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")) >= 2
        )
        
        # Find all images
        images = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
        
        if len(images) > 0:
            # Click the VERY LAST image (Index -1)
            print("Found images, clicking the last one (Middle Nav).")
            images[-3].click()
        else:
            print("Error: No images found for navigation.")
            
    except Exception as e:
        print(f"Error clicking middle nav button: {e}")

def click_nav_left(driver):
    try:
        # Wait for the navigation bar to likely be loaded (Wait for at least 2 images)
        WebDriverWait(driver, 10).until(
            lambda d: len(d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")) >= 2
        )
        
        # Find all images
        images = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
        
        if len(images) > 0:
            # Click the VERY LAST image (Index -1)
            print("Found images, clicking the last one (Middle Nav).")
            images[-2].click()
        else:
            print("Error: No images found for navigation.")
            
    except Exception as e:
        print(f"Error clicking middle nav button: {e}")

#Generate random 4 digit code and check to not have same as current pin
def generate_random_pin(exclude_pin=None):

    while True:
        new_pin = [str(random.randint(0, 9)) for _ in range(4)]
        
        if exclude_pin and new_pin == exclude_pin:
            continue # Try again
            
        return new_pin
    

#For entering default OTP 1,2,3,4,5,6
def enter_OTP(driver, digits=None):

    if digits is None:
        digits = ["1", "2", "3", "4", "5", "6"]

    print(f"Entering PIN sequence: {digits}")

    for digit in digits:
        try:
            #uses click element so it still try to find the digit withtin 2 seconds
            click_element(driver, AppiumBy.ACCESSIBILITY_ID, digit, timeout=2)
        except Exception:
            print(f"Stopped at digit '{digit}' (Element not found or screen changed).")
            break


#To find the element, get the bound of it and move from left to right within the element
def swipe_element_right(driver, element, duration_ms=150):
    # 1. Get Element Coordinates
    location = element.location
    size = element.size
    
    # 2. Calculate Start (Left) and End (Right) Points
    # Y is always the middle of the element
    center_y = int(location['y'] + (size['height'] / 2))
    
    # Start at 15% width (Left side)
    start_x = int(location['x'] + (size['width'] * 0.15))
    
    # End at 90% width (Right side)
    end_x = int(location['x'] + (size['width'] * 1))
    
    print(f"Swiping from {start_x} to {end_x} at Y={center_y}")

    # 3. Perform Swipe Action (W3C Standard)
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    
    # Move to Start
    actions.w3c_actions.pointer_action.move_to_location(start_x, center_y)
    actions.w3c_actions.pointer_action.pointer_down()
    
    # Drag to End (Simulating the swipe duration)
    actions.w3c_actions.pointer_action.pause(duration_ms / 300) # Pause to simulate hold/drag
    actions.w3c_actions.pointer_action.move_to_location(end_x, center_y)
    
    # Release
    actions.w3c_actions.pointer_action.pointer_up()
    actions.perform()


#To locate the switch that is next to the "element_text" and click it, for example, button in the same row as "Hide Account"
def click_switch_next_to_text(driver, element_text):
    try:
        # 1. Find the Text Element (Anchor)
        # We look for any element that contains the text/content-desc
        xpath = f"//*[contains(@text, '{element_text}') or contains(@content-desc, '{element_text}')]"
        element = driver.find_element(AppiumBy.XPATH, xpath)
        
        # 2. Calculate Coordinates
        # Y: The exact vertical center of the text element
        element_y = element.location['y'] + (element.size['height'] / 2)
        
        # X: 90% of the screen width (to ensure we hit the switch on the right)
        window_size = driver.get_window_size()
        target_x = window_size['width'] * 0.90
        
        print(f"Clicking switch for '{element_text}' at [{target_x}, {element_y}]")

        # 3. Perform Tap
        actions = ActionChains(driver)
        actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
        actions.w3c_actions.pointer_action.move_to_location(target_x, int(element_y))
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pause(0.1)
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()
        
    except Exception as e:
        print(f"Error clicking switch for '{element_text}': {e}")


def click_right_side_by_screen(driver, element):
    """
    Clicks the far right edge of the screen at the vertical center (Y) of the provided element.
    """
    # 1. Calculate Y (Vertical Center of the element)
    element_y = element.location['y'] + (element.size['height'] / 2)
    
    # 2. Calculate X (90% of SCREEN Width)
    window_size = driver.get_window_size()
    target_x = window_size['width'] * 0.90
    
    print(f"Clicking at Screen Coordinates: [{target_x}, {element_y}]")

    # 3. Perform Tap
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(int(target_x), int(element_y))
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pause(0.1)
    actions.w3c_actions.pointer_action.pointer_up()
    actions.perform()

#Identify the first account row by checking for "USD" or "KHR" in content-desc and ignoring "Summary" in title, and click on the 3 dots icon in the first account row
def click_first_account_menu(driver, timeout=10):
    """
    Finds the first valid account row (ignoring 'Summary' header) 
    and clicks the 3-dot menu icon (the last image in that row).
    """
    print("Attempting to find first account and open menu...")
    
    # 1. Complex Locator: Find rows with Currency but NOT 'Summary'
    account_rows_locator = (AppiumBy.XPATH, "//android.view.View[(contains(@content-desc, 'USD') or contains(@content-desc, 'KHR')) and not(contains(@content-desc, 'Joint Account')) and not(contains(@content-desc, 'Summary'))]")
    try:
        # Wait for rows to appear
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(account_rows_locator)
        )
        
        # Find all matching rows
        account_list = driver.find_elements(*account_rows_locator)

        if len(account_list) > 0:
            first_row = account_list[0]
            print(f"Found Account Row: {first_row.get_attribute('content-desc').split('|')[0]}") # Log just the ID part if possible

            # 2. Find ALL images inside this specific row
            images = first_row.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
            
            if len(images) >= 2:
                # Click the LAST image (Standard UI: Profile is first, Menu is last)
                print("Clicking the 3-dot menu icon...")
                images[-1].click()
                return True
            else:
                print("Error: Row found, but it didn't have enough images (Profile + Menu).")
                return False
        else:
            print("Error: No account rows found.")
            return False

    except Exception as e:
        print(f"Failed to click first account menu: {e}")
        return False
    

def click_second_account_menu(driver, timeout=10):
    """
    Finds the SECOND valid account row and clicks its 3-dot menu icon.
    """
    print("Attempting to find second account and open menu...")
    
    # 1. Locator (Same as before)
    account_rows_locator = (AppiumBy.XPATH, "//android.view.View[(contains(@content-desc, 'USD') or contains(@content-desc, 'KHR')) and not(contains(@content-desc, 'Summary'))]")

    try:
        # Wait for rows
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(account_rows_locator)
        )
        
        # Find all matching rows
        account_list = driver.find_elements(*account_rows_locator)

        # CHECK: Do we have at least 2 accounts?
        if len(account_list) >= 2:
            # CHANGE: Get index [1] for the Second Account
            second_row = account_list[1]
            
            # Log the ID for debugging
            print(f"Found Second Account Row: {second_row.get_attribute('content-desc').split('|')[0]}") 

            # 2. Find ALL images inside this specific row
            images = second_row.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView")
            
            if len(images) >= 2:
                # Click the LAST image (The menu is always the last item in the row)
                print("Clicking the 3-dot menu icon on the second account...")
                images[-1].click()
                return True
            else:
                print("Error: Second row found, but it didn't have enough images.")
                return False
        else:
            print(f"Error: Wanted 2nd account, but only found {len(account_list)} accounts.")
            return False

    except Exception as e:
        print(f"Failed to click second account menu: {e}")
        return False



def click_first_fixed_deposit_menu(driver, timeout=10):
    """
    Finds the first Fixed Deposit row and clicks the right edge (Screen Coordinates)
    to hit the menu button, ignoring internal DOM structure.
    """
    print("Attempting to find first Fixed Deposit and open menu...")
    
    # 1. Find the Row (Smart Locator)
    # Checks for 'Fixed Deposit' text but ignores 'Summary'
    fd_row_xpath = "//android.view.View[contains(@content-desc, 'Fixed Deposit') and not(contains(@content-desc, 'Summary'))]"

    try:
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((AppiumBy.XPATH, fd_row_xpath))
        )
        
        # Get all valid rows
        fd_list = driver.find_elements(AppiumBy.XPATH, fd_row_xpath)

        if len(fd_list) > 0:
            first_row = fd_list[0]
            
            # Log what we found to be sure
            text_preview = first_row.get_attribute('content-desc').splitlines()[0]
            print(f"Found Row: {text_preview}")

            # 2. FORCE CLICK the right side
            # Instead of looking for a child element, we calculate the coordinates 
            # of the row and tap the far right edge.
            print("Force-clicking the right edge of this row...")
            click_right_side_by_screen(driver, first_row)
            
            return True
        else:
            print("Error: No Fixed Deposit rows found.")
            return False

    except Exception as e:
        print(f"Failed to click FD menu: {e}")
        return False
    

def close_personal_menu_popup_if_displayed(driver, timeout=5):
    """
    Checks if the 'Edit Your Personal Menu' popup appears.
    If yes, clicks the 'X' (ImageView) to close it.
    If no, skips without error.
    """
    # We use 'contains' to avoid the long text.
    # We look for the ImageView inside that container (The X button).
    xpath = "//android.view.View[contains(@content-desc, 'Edit Your Personal Menu')]//android.widget.ImageView"

    try:
        print("Checking for 'Personal Menu' popup...")
        
        # Wait specifically for the popup (short timeout usually is better for optional popups)
        close_button = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((AppiumBy.XPATH, xpath))
        )
        
        # If found, click it
        close_button.click()
        print("Popup detected and closed.")

    except TimeoutException:
        # If not found within timeout, just ignore and continue
        print("Popup not displayed, skipping.")
    except Exception as e:
        print(f"Error handling popup: {e}")