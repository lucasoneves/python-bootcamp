import random

welcome = "Welcome to the Number Guessing Game! \nI'm thinking of a number between 1 and 100."
game_over = False
print(welcome)
cpu_number = random.randint(1, 100)
user_lifes = 0
game_level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

if game_level == 'hard':
  user_lifes = 5
elif game_level == 'easy':
  user_lifes = 10

print(f"VocÊ tem {user_lifes} chances")

def end_game(game_status):
  finished = game_over
  if game_status:
    finished = True
  

def run_game():
  user_guess = int(input("Qual seu palpite: "))
  print(cpu_number)

  if user_guess == cpu_number:
    print(f"Você adivinhou! O número é {cpu_number}")
    return True

  return False

while not game_over:
  game_over = run_game()