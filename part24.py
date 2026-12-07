# membership operators

letter = input('Guess a letter in a secret workd: ')

word = "ghost"

if letter in word:
    print(f'There is a {letter}')
else:
    print(f'{letter} was not found')
