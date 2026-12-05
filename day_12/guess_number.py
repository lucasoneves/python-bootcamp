import random
"""Refatorar código no futuro"""
welcome = "Welcome to the Number Guessing Game! \nI'm thinking of a number between 1 and 100."
game_over = False
cpu_number = random.randint(1, 100)
user_lifes = 0
print(welcome)
game_level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

if game_level == 'hard':
  user_lifes = 5
elif game_level == 'easy':
  user_lifes = 10
  
def run_game(user_lifes):
  global cpu_number

  user_guess = int(input("Qual seu palpite: "))
  print("Número sorteado ->", cpu_number)

  if user_guess == cpu_number:
    print(f"Você adivinhou! O número é {cpu_number}")
    return user_lifes, True
  else:
    user_lifes -= 1
    print("Vidas", user_lifes)

  if user_lifes == 0:
    print("Você ficou sem vidas.")
    return user_lifes, True

  return user_lifes, False

while not game_over:
  user_lifes, game_over = run_game(user_lifes)