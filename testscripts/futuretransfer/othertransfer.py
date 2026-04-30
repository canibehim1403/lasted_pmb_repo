import time
from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.action_chains import ActionChains
from utils.actions import click_element, enter_OTP ,click_home_button, enter_password_if_displayed, click_second_account_menu, click_nav_left, click_first_account_menu, close_personal_menu_popup_if_displayed, enter_text, swipe_element_right


def run_test(driver):
    try:
        # FIRST CLICK — replace with touch action at (713, 3034)
        click_nav_left(driver)
        close_personal_menu_popup_if_displayed(driver)

        
        # Future Transfer
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Future Transfer")
        enter_password_if_displayed(driver, WebDriverWait(driver, 10))
        click_element(driver, AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.ImageView").instance(3)')    
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Other Account Transfer")
        
        time.sleep(3)
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Select Account")
        click_first_account_menu(driver)

        enter_text(driver, AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText")', "000010890")
        driver.press_keycode(66)

        enter_text(driver, AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(1)', "168")
        driver.press_keycode(66)

        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Schedule Date")
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Confirm")
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Save")

        slider = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Swipe to Confirm"))
        )
        swipe_element_right(driver, slider)
        enter_password_if_displayed(driver, WebDriverWait(driver, 10))
        enter_OTP(driver)
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Close")


    finally:
        print("Future Transfer Other Transfer test completed")