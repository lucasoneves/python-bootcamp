values = [-100, -500, -20]

current_val = values[0]
for value in values:
  if value > current_val:  # noqa: PLR1730
    current_val = value

print("Maior valor: ", current_val)