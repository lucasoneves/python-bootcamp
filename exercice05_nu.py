# Return the first ID occurring exactly once, or -1 if none exists.

def firts_single_ocurrence(data):
  updated_item = []
  for key, value in enumerate(data):
    updated_item.append(value)
    if data.count(value) > 1:
      updated_item.remove(value)
  if updated_item:
    return updated_item[0]
  else:
    return -1
  
print(firts_single_ocurrence([2, 1, 1, 3, 3, 3, 20, 30]))