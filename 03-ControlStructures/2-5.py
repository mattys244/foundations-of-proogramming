###
# Calculates and prints the quarter of the year for a given
# month number (1..12)
#



def get_quarter(month):
    if month < 1 or month > 12:
        return None
    if month <= 3:
        return 1
    if month <= 6:
        return 2
    if month <= 9:
        return 3
    return 4


print(get_quarter(4))