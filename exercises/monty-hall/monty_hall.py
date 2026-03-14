# Monty Hall Problem simulation.
#
# A car is hidden behind one of 3 doors. The contestant picks a door.
# The host opens a different door that does not have the car.
# The contestant can then switch to the remaining door or stick with their choice.
#
# Counterintuitive result: switching wins 2/3 of the time.

from random import choice, randrange


def set_simulation():
    while True:
        try:
            nb_of_games = int(input('How many games should I simulate? '))
            if nb_of_games <= 0:
                raise ValueError
            break
        except ValueError:
            print('Incorrect input, try again.')
    while True:
        response = input('Should the contestant switch? ').strip().lower()
        if response in {'yes', 'y'}:
            contestant_switches = True
            print('Contestant will switch doors.')
            break
        if response in {'no', 'n'}:
            contestant_switches = False
            print('Contestant will not switch doors.')
            break
        print('Incorrect input, try again.')
    return nb_of_games, contestant_switches


def simulate(nb_of_games_to_display=6):
    nb_of_games, contestant_switches = set_simulation()
    print()
    nb_of_wins = 0

    for i in range(nb_of_games):
        doors = ['A', 'B', 'C']
        winning_door = choice(doors)

        if i < nb_of_games_to_display:
            print(f'\tCar is behind door {winning_door}.')

        first_chosen_door = doors.pop(randrange(3))

        if i < nb_of_games_to_display:
            print(f'\tContestant chooses door {first_chosen_door}.')

        if first_chosen_door == winning_door:
            opened_door = doors.pop(randrange(2))
            if contestant_switches:
                second_chosen_door = doors[0]
            else:
                second_chosen_door = first_chosen_door
                nb_of_wins += 1
        else:
            doors.remove(winning_door)
            opened_door = doors[0]
            if contestant_switches:
                second_chosen_door = winning_door
                nb_of_wins += 1
            else:
                second_chosen_door = first_chosen_door

        if i < nb_of_games_to_display:
            print(f'\tHost opens door {opened_door}.')
            result = 'wins' if second_chosen_door == winning_door else 'loses'
            print(f'\tContestant chooses door {second_chosen_door} and {result}.\n')
        elif i == nb_of_games_to_display:
            print('...\n')

    print(f'Contestant won {nb_of_wins / nb_of_games * 100:.2f}% of games.')


if __name__ == '__main__':
    simulate()
