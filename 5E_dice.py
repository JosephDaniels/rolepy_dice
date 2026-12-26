def roll_with_advantage():
    """ Rolls two twenty sided dice and returns the higher number.
     Used for DnD 5E."""
    low_roll, high_roll = 0, 0
    roll_1, roll_2 = random.randint(1, 20), random.randint(1, 20)
    if roll_1 >= roll_2:
        low_roll, high_roll = roll_2, roll_1
    elif roll_2 > roll_1:
        low_roll, high_roll = roll_1, roll_2
    return low_roll, high_roll


def roll_with_disadvantage():
    """ Rolls two twenty sided dice and returns the higher number.
     Used for DnD 5E."""
    low_roll, high_roll = 0, 0
    roll_1, roll_2 = random.randint(1, 20), random.randint(1, 20)
    if roll_1 <= roll_2:
        low_roll, high_roll = roll_1, roll_2
    elif roll_2 < roll_1:
        low_roll, high_roll = roll_2, roll_1
    return low_roll, high_roll