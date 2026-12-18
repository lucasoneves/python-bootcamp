
try:
  age = int(input("What's your age: \n"))
except ValueError:
  print("Fez merda aí!@")
  age = int(input("What's your age: \n"))
  
if age > 18:
  print(f"Com {age} anos você já pode dirigir!")
else:
  print(f"Você tem somente {age} anos! Ainda não pode tirar a carta de habilitação")