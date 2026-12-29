def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2**(number-1)

def total():
    tot = 0
    for square_box in range(1,65):
        tot += square(square_box)
    return tot
