def find_pairs(num_string):
  pairs = set()
  numbers = list(map(int, num_string.split()))

  for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
      if numbers[i] < numbers[j]:
        pairs.add((numbers[i],numbers[j]))
      else:
        pairs.add((numbers[j],numbers[i]))  
      
  return pairs        

# Test cases
assert find_pairs("7 3 99") == {(7, 99), (3, 7), (3, 99)}
assert find_pairs("2 1") == {(1, 2)}
assert find_pairs("24 7 365 94") == {(7, 94), (24, 94), (94, 365), (7, 365), (24, 365), (7, 24)}
assert find_pairs("94") == set()

print("All tests passed!")
print("Finished early? Discuss time & space complexity")