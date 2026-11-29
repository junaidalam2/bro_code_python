import random

# rock, paper, scissors game

winning_conditions = {'paper': 'rock', 'rock': 'scissors', 'scissors': 'rock'}
options = list(winning_conditions.keys())
is_running = True
player_choice = None
games_won = 0
games_lost = 0
games_tied = 0


while is_running:

    player_choice = input("type one of 'rock', 'paper', or 'scissors' or press 'q' to quit: ").lower()

    if player_choice.lower() == 'q':
        is_running = False
        break

    while player_choice not in options:
        print('Invalid input')
        player_choice = input("type one of 'rock', 'paper', or 'scissors' or press 'q' to quit: ").lower()

        if player_choice.lower() == 'q':
            is_running = False
            break

    computer_choice = random.choice(options)
    print(f'Computer choice: {computer_choice}')

    if player_choice == computer_choice:
        print(f'No winner as both the computer and you selected {player_choice}.')
        games_tied += 1
    elif winning_conditions.get(player_choice) == computer_choice:
        print(f'You win! {player_choice} beats {computer_choice}.')
        games_won += 1
    elif winning_conditions.get(computer_choice) == player_choice:
        print(f'You lose! {computer_choice} beats {player_choice}.')
        games_lost += 1


print(f'Summary: You won {games_won} games, lost {games_lost} games and tied {games_tied} games. Thanks for playing!')



