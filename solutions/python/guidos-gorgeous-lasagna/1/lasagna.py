EXPECTED_BAKE_TIME=40

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining."""
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    pass
bake_time_remaining(30)


def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutres
    
    parameters:
            number_of_layers(int): The no.of layers in lasagna."""
    preparation_time_in_minutes=number_of_layers*2
    # print(preparation_time_in_minutes)
    return preparation_time_in_minutes
preparation_time_in_minutes(2)


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.

    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.

    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna
    layers and the time already spent baking the lasagna. It calculates
    the total elapsed minutes spent cooking (preparing + baking).
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
elapsed_time_in_minutes(3,20)
