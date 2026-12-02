# 1- Opção para o usuário "encode" ou "decode"
# 2- Usuário digita a mensagem
# 3- Usuário escolhe a quantidade de letras para codificar.
# 4- Retorna a palavra codificada.
# 5- O número de letras é contado a partir da letra do alfabeto: Ex: 4 letras e a letra é A -> (A, b, c, d, e): A nova letra é D
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

finished = False


def operation_valid(operation):
  if operation != 'encode' and operation != 'decode':
    print("Operação não reconhecida!")
    return False
  else:
    return True
  
def caesar(original_text, shift_amount, direction):
  word_encrypt = ''
    
  for letter in original_text:
    if letter in alphabet:
      index = alphabet.index(letter)
          
      if direction == 'encode':
        new_index = index + shift_amount
      else:
        new_index = index - shift_amount
      
      new_index %= len(alphabet)
      word_encrypt += alphabet[new_index]
    else:
      word_encrypt += letter
  
  return word_encrypt

def calculate_caesar():
  operation = input("Digite 'encode' para codificar ou 'decode' para descodificar \n").lower()
  if operation_valid(operation):
    user_message = input("Digite o texto desejado: \n").lower()
    shift_number = int(input("Quantas letras quer para contar? \n"))

    return caesar(user_message, shift_number, operation)

def go_again():
  while True:
    try_again = input("Wanna go again? y/n \n").lower()

    if try_again == 'y':
      return True
    elif try_again == 'n':
      return False
    else:
      print("Digite uma opção válida: tente novamente.")
  
while not finished:
  result = calculate_caesar()
  if result is not None:
    print(result)

  if not go_again():
    print("Good Bye!!")
    finished = True
    