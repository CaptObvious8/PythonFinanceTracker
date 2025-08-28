#!/usr/bin/python3

## Python program to create a basic finance report
## NOTE: program does not remember things between sessions

from datetime import datetime
import decimal

# because rounding sucks in python
decimal.getcontext().rounding = decimal.ROUND_HALF_UP


## Functions
def round_half_up(num: float, dec_places: int):
    """Rounds half-up instead of python default rounding to half-even.

    Args:
        num (float): the number to round
        dec_places (int): the number of places to round to

    Returns:
        float: the number in the first argument rounded to the number of decimal places in the second argument
    """
    dec_num = decimal.Decimal(str(num))
    rounded = round(dec_num, dec_places)
    return float(rounded)


def is_float(test_val):
    """Tests if value given is convertible to float and returns True or False based on this.

    Args:
        test_val (Any): The value to test if convertible to float

    Returns:
        bool: True if input value convertible to float, false otherwise
    """
    try:
        float(test_val)
        return True
    except ValueError:
        return False


def properSign(num: float):
    """Writes negative and positive currency values properly. Does not do proper rounding.

    Args:
        num (float): the number to convert to a currency

    Returns:
        str: the string to print out
    """
    if(num < 0):
        num *= -1
        return f'-${num:.2f}'
    else:
        return f'${num:.2f}'


def display_menu():
    """Display the main menu
    """
    print(" 1: Add an expense")
    print(" 2: Add an income")
    print(" 3: View finance report")
    print(" 4: View summary statistics")
    print(" q: Quit application")


## Classes
class ExpensesTracker:
    """Object to track expenses.

    Constructors:

    __init__()

    Methods:

    add_expense(),
    get_expenses(),
    set_expenses()

    Properties:

    _expenses
    """
    def __init__(self):
        self._expenses = []

    def add_expense(self, amount: float):
        """Add an expense with the current date and time.

        Args:
            amount (float): The amount of the expense
        """
        # if not is_float(amount):
        #     raise ValueError("ERROR: Please input numbers only for expenses")

        timestamp = datetime.now()
        expense = [round_half_up(amount, 2), timestamp.strftime('%Y-%m-%d %H:%M:%S.%f')]

        self._expenses.append(expense)

    def get_expenses(self):
        """Return the list of expenses

        Returns:
            _expenses (list): The list of expenses
        """

        return self._expenses

    def set_expenses(self, expenses):
        """Set the list of expenses (overwriting existing expenses)

        Args:
            expenses (list): New list of expenses, with amount and time for each
        """

        if isinstance(expenses, list):
            self._expenses = expenses
        else:
            raise ValueError("Expenses must be a list of expense entries.")


class IncomesTracker:
    """Object to track income.

    Constructors:

    __init__()

    Methods:

    add_income(),
    get_incomes(),
    set_incomes()

    Properties:

    _incomes
    """
    def __init__(self):
        self._incomes = []

    def add_income(self, amount: float):
        """Add an income with the current date and time.

        Args:
            amount (float): The amount of the income
        """
        # if not is_float(amount):
        #     raise ValueError("ERROR: Please input numbers only for incomes")

        timestamp = datetime.now()
        income = [round_half_up(amount, 2), timestamp.strftime('%Y-%m-%d %H:%M:%S.%f')]

        self._incomes.append(income)

    def get_incomes(self):
        """Return the list of incomes

        Returns:
            _incomes (list): The list of incomes
        """

        return self._incomes

    def set_incomes(self, incomes):
        """Set the list of incomes (overwriting existing incomes)

        Args:
            incomes (list): New list of incomes, with amount and time for each
        """

        if isinstance(incomes, list):
            self._incomes = incomes
        else:
            raise ValueError("Incomes must be a list of income entries.")



# ## Object Tests
# Expenses = ExpensesTracker()

# amount = input("Please enter an expense: ")

# Expenses.add_expense(amount)

# print(Expenses.get_expenses())


# Incomes = IncomesTracker()

# amount = input("Please enter an income: ")

# Incomes.add_income(amount)

# print(Incomes.get_incomes())


## Main

def main():
    Expenses = ExpensesTracker()
    Incomes = IncomesTracker()
    print("Finance Tracking App")
    print(" What would you like to do?")
    while True:
        display_menu()
        choice = input("Please select an option: ")
        print()
        if choice == '1':
            # Code to add an expense
            amount = input("Please enter an expense: ")
            while(not is_float(amount) or amount == "inf" or amount == "-inf" or amount == "+inf"):  # don't let them continue if they didn't input a float
                print("Please input a number.")
                amount = input("Please enter an expense: ")
            Expenses.add_expense(amount)

        elif choice == '2':
            # Code to add an income
            amount = input("Please enter an income: ")
            while(not is_float(amount) or amount == "inf" or amount == "-inf" or amount == "+inf"):  # don't let them continue if they didn't input a float
                print("Please input a number.")
                amount = input("Please enter an income: ")
            Incomes.add_income(amount)

        elif choice == '3':
            # Code to view finance report
            # Retrieve and print the expenses
            print("Current Expenses:")
            for [expense, timestamp] in Expenses.get_expenses():
                print(properSign(expense), "  ", timestamp)

            print()
            # Retrieve and print the incomes
            print("Current Incomes:")
            for [income, timestamp] in Incomes.get_incomes():
                print(properSign(income), "  ", timestamp)

        elif choice == '4':
            # Code to view summary statistics
            print("Total Expenses:")
            total_expenses = 0
            for [expense, timestamp] in Expenses.get_expenses():
                total_expenses += expense
            if(total_expenses < 0):  # expenses should never be negative
                print("Warning: Expenses are negative. This shouldn't happen!")
                # total_expenses = 0
            print(properSign(total_expenses))

            print("Total Income:")
            total_incomes = 0
            for [income, timestamp] in Incomes.get_incomes():
                total_incomes += income
            if(total_incomes < 0):  # income should never be negative
                print("Warning: Income is negative. This shouldn't happen!")
                # total_incomes = 0
            print(properSign(total_incomes))

            print("Net Balance:")
            net_balance = total_incomes - total_expenses
            print(properSign(net_balance))

        elif choice == 'q':
            print("Quitting application.")
            break
        else:
            print("Invalid choice, please try again.")

        print()

main()
