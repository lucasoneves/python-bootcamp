# Return a dictionary mapping each ID to its occurrence count.

def item_ocurrence(data):
  new_items = {}
  for item in data:
    new_items[item] = data.count(item)
    
  return new_items
    
item_ocurrence(["A", "B", "C", "A"])