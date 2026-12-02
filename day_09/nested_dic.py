players = [
  {"Name": "Carlos Miguel", "Shirt_Number": 1, "Position": "Goleiro"},
  {"Name": "Giay", "Shirt_Number": 4, "Position": "Defensor"},
  {"Name": "Gustavo Gomez", "Shirt_Number": 15, "Position": "Defensor"},
  {"Name": "Murilo", "Shirt_Number": 26, "Position": "Defensor"},
  {"Name": "Alexander Barboza", "Shirt_Number": 2, "Position": "Defensor"},
  {"Name": "Piquerez", "Shirt_Number": 22, "Position": "Defensor"},
  {"Name": "Lucas Evangelista", "Shirt_Number": 30, "Position": "Meia"},
  {"Name": "Marlon Freitas", "Shirt_Number": 17, "Position": "Meia"},
  {"Name": "Jhon Arias", "Shirt_Number": 11, "Position": "Meia"},
  {"Name": "Flaco Lopez", "Shirt_Number": 42, "Position": "Atacante"},
  {"Name": "Sosa", "Shirt_Number": 19, "Position": "Atacante"},
]

for item in players:
  print(f"{item["Shirt_Number"]} - {item["Name"]}")