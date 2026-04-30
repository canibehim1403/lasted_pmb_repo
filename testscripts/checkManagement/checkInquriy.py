import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.actions import click_element, click_first_account_menu, click_home_button, enter_password_if_displayed, click_nav_left, close_personal_menu_popup_if_displayed, swipe_element_right

def run_test(driver):
    
    try:
    
        click_nav_left(driver)
        close_personal_menu_popup_if_displayed(driver)
        click_element(driver,AppiumBy.ACCESSIBILITY_ID, "Check Management")
        enter_password_if_displayed(driver, WebDriverWait(driver, 10), digits=["3","3","3","3"])

        click_element(driver,AppiumBy.ACCESSIBILITY_ID, "Check Inquiry")
        time.sleep(3)
        click_element(driver,AppiumBy.ACCESSIBILITY_ID, "Select Account")
        click_first_account_menu(driver)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((AppiumBy.XPATH, "//android.view.View[contains(@content-desc, 'NEW')]"))
        )
        click_home_button(driver)
        pass

    finally:
        print("Check Inquiry test completed")

