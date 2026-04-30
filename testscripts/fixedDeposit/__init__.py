from .inspectSummary import run_test as run_inspectSummary
from .delinkFD import run_test as run_delinkFD

#Import all the test scripts under main function "Account" and put it as a list to later run in main.py


FIXED_DEPOSIT = [
    # run_inspectSummary,
    run_delinkFD
]
 