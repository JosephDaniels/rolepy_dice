import random

MAX_SIDES = 10000
MAX_DICE = 100

COMMON_DICE_VALUES = [2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 30, 100, 1000]

"""
This script is an extension of the random module that lets you invoke
specific dice and then re-roll them.

It's basically to clean up some code in other modules, it was intended
for use with the Rolepy system, which is a DnD 3.5 system that uses
Discord for interfacing and interacting with the players.

With the new update, it now has the ability to roll d10s in the WoD system.
"""


def parse_dice_command(command_line):  ## for example rolld6 or roll2d6
    '''
Rolls multiple dice, and then adds a modifier on at the end.

I plan on making another command for magic missiles that adds the modifier
on EVERY dice roll. Not sure what to call that one yet.

    '''
    command_line = command_line.lower().strip()  ## So !Roll works the same as !roll
    command_line = command_line.removeprefix("!roll").removeprefix("roll")  ## Remove leading exclamation and roll command
    command_line = command_line.strip() ## Removes whitespace
    num_dice, rest_of_line = command_line.split('d')  ## Splits number dice and dice type

    # modifier equals zero if none specified
    dice_type, modifier, modifier_text = rest_of_line, 0, ""
    if '+' in rest_of_line:
        dice_type, amount = rest_of_line.split('+')
        modifier = int(amount)
        modifier_text = "+" + str(modifier)
    elif '-' in rest_of_line:
        dice_type, amount = rest_of_line.split('-')
        modifier = -int(amount)
        modifier_text = str(modifier)

    # convert the parsed parts into numbers, etc.
    num_dice = int(num_dice or 1)
    dice_type = int(dice_type)

    ## Do all of the actual dice rolls
    dice_results = [rolld(dice_type) for _ in range(num_dice)]
    dice_total = max(1, sum(dice_results) + modifier)  ## add results together

    ## Formatting the modifier as feedback to the player
    return dice_total, num_dice, dice_results, "d" + str(dice_type), modifier_text  ## add the d back in


def coinflip():
    "Returns heads or tails."
    coin_sides = ["heads","tails"]
    return random.choice(coin_sides)
def choose_rock_paper_scissors():
    "Returns a rock, paper or scissors."
    choices = ["rock","paper","scissors"]
    return (random.choice(choices))
def rolld(n):
    """
    Rolls a dice give (n) number of sides.
    Max sides given the constants MAX_SIDES.
    """
    if not 2 <= n <= MAX_SIDES:
        raise ValueError(f"dice need 2 to {MAX_SIDES} sides, not {n}")
    return random.randint(1, n)

def roll_stats():
    stats = []
    rolls_detail = []

    for _ in range(6):
        rolls = sorted([random.randint(1, 6) for _ in range(4)])
        total = sum(rolls[1:])  # drop lowest
        stats.append(total)
        rolls_detail.append(rolls)

    return stats, rolls_detail

def test():
    print(parse_dice_command("!roll1d20"))
    print(parse_dice_command("!roll 1d20"))
    print(parse_dice_command("!rOll 1D20"))

if __name__ == "__main__":
    test()
