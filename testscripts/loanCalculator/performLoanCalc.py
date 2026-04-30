from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.actions import click_element, enter_text, click_home_button, enter_password_if_displayed, click_nav_left, close_personal_menu_popup_if_displayed, swipe_element_right





def run_test(driver):
    
    try:
        
        #Terms & Conditions
        # FIRST CLICK — replace with touch action at (713, 3034)
        click_nav_left(driver)
        close_personal_menu_popup_if_displayed(driver)
        click_element(driver,AppiumBy.ACCESSIBILITY_ID, "Loan Calculator")
        enter_text(driver, AppiumBy.XPATH, "(//android.widget.EditText)[1]", "250")
        enter_text(driver, AppiumBy.XPATH, "(//android.widget.EditText)[2]", "6")
        enter_text(driver, AppiumBy.XPATH, "(//android.widget.EditText)[3]", "2.5")
        driver.press_keycode(66)
        swipe_element_right(driver, driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Swipe to Calculate"))
        WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "View Amortization Table")) 
        )
        click_home_button(driver)

        pass

    finally:
        print("Perform Loan Calculator test completed")

