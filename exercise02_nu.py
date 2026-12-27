# Count strictly positive amounts.

def count_positive_numbers(numbers):
  count = 0
  for num in numbers:
    if num > 0:
      count += 1
  
  return count

print(count_positive_numbers([]))