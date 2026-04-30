from drivers.driver_factory import create_driver
from testscripts.threeclicks import THREETAP_MENU
from testscripts.account import ACCOUNT
from testscripts.favorites import FAVORITES
from testscripts.fixedDeposit import FIXED_DEPOSIT
from testscripts.futuretransfer import FUTURE_TRANSFER
from testscripts.loanCalculator import LOAN_CALCULATOR
from testscripts.checkManagement import CHECK_MANAGEMENT

# For test running functions one at a time
def main():
    driver = create_driver()
    try:
        for test_func in FUTURE_TRANSFER:
            print(f"Running {test_func.__name__}...")
            test_func(driver)
    finally:
        driver.quit()
        print("Driver closed")

if __name__ == "__main__":
    main()


#For test running all function in one go
# def main():
#     driver = create_driver()
    
#     all_testing_function = [
#         # THREETAP_MENU,
#         ACCOUNT,
#         FAVORITES,
#         # FIXED_DEPOSIT,
#         # FUTURE_TRANSFER,
#         LOAN_CALCULATOR,
#         CHECK_MANAGEMENT
#     ]

#     try:
#         for function in all_testing_function:
            
#             for test_func in function:
#                 print(f"--- Running {test_func.__name__} ---")
                
#                 test_func(driver)
                
#                 print(f"--- {test_func.__name__} Completed ---\n")

#     except Exception as e:
#         print(f"CRITICAL ERROR: Execution stopped due to: {e}")

#     finally:
#         driver.quit()
#         print("Driver closed")

#     if __name__ == "__main__":
#         main()