from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.actions import click_element, click_home_button, enter_password_if_displayed, click_first_fixed_deposit_menu
import random


def run_test(driver):
    try:
        click_element(driver, AppiumBy.ACCESSIBILITY_ID, "Fixed Deposit")
        enter_password_if_displayed(driver, WebDriverWait(driver, 10))
        click_first_fixed_deposit_menu(driver)


    finally:
        print("Create favorite test completed")

