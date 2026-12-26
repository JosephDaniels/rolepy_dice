def roll_wod_dice(dice_pool, eight_again=False, nine_again=False):
    """ Takes a dice roll command and returns a completed message. """
    success_values = [8, 9, 10]
    successes = 0
    rolled_dice = []
    bonus_dice = 0  # Special variable holding dice to be re-rolled
    rerolls = 0  # The resulting rerolls that occurred

    for dice in range(dice_pool):  # for each dice in the dice pool
        dice_result = random.randint(1, 10)  # roll a dice
        rolled_dice.append(dice_result)  # save that dice result
        if dice_result in success_values:  ## Rolled 8, 9 or 10
            successes += 1  ## Gains a success
            if dice_result == 10:
                bonus_dice += 1
            elif eight_again == True:  ## any success gives a bonus dice
                bonus_dice += 1
            elif (nine_again == True) and (dice_result >= 9):
                bonus_dice += 1

    while bonus_dice > 0:
        dice_result = random.randint(1, 10)
        rolled_dice.append(dice_result)
        if dice_result in success_values:  ## Rolled 8, 9 or 10
            successes += 1
            if dice_result == 10:
                bonus_dice += 1
            elif eight_again == True:  ## any success gives a bonus dice
                bonus_dice += 1
            elif (nine_again == True) and (dice_result >= 9):
                bonus_dice += 1
        bonus_dice -= 1
        rerolls += 1

    return rolled_dice, successes, rerolls