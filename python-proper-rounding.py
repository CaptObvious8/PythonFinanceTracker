# NOTE: THIS IS SLOW!!!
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
        float: the number in the first argument rounded to the number of decimal
        places in the second argument
    """
    dec_num = decimal.Decimal(str(num))
    rounded = round(dec_num, dec_places)
    return float(rounded)



## for python 2
#def round_half_up(num, dec_places):
#    """Rounds half-up instead of python default rounding to half-even.
#
#    Args:
#        num (float): the number to round
#        dec_places (int): the number of places to round to
#
#    Returns:
#        float: the number in the first argument rounded to the number of decimal
#        places in the second argument
#    """
#    dec_num = decimal.Decimal(str(num))
#    rounded = round(dec_num, int(dec_places))
#    return float(rounded)

