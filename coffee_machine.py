# Coffee Machine
list_coffee = [
  {"name": "espresso", "id": 1, "milk": 0, "water": 200, "coffee": 50},
  {"name": "latte", "id": 2, "milk": 100, "water": 150, "coffee": 30},
  {"name": "cappucino", "id": 3, "milk": 100, "water": 100, "coffee": 30}
]

milk_amount: int = 1000
coffee_amount: int = 2000
water_amount: int = 20

ADMIN = 5874

machine_on = True

def getItemSelected(option, collection):
  return next(item for item in collection if item["id"] == option)

while machine_on:
  

  try:
    coffee_option = int(input("What would you like? ((1)espresso/(2)latte/(3)cappuccino): "))
  except ValueError:
    print("Opção inválida. Digite um número.")
    continue
  
  if coffee_option == ADMIN:
    machine_on = False
    print("Turning off machine")
  
  else:
    try:
      selected = getItemSelected(coffee_option, list_coffee)
      if water_amount < selected["water"]:
        print("Água acabou!")
      else:
        print(f"Aqui está sua bebida: {selected['name']}")
    except StopIteration:
      print("Bebida não encontrada. Digite as opções abaixo")