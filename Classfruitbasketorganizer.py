basket1={"apple", "banana","mango","orange"}
basket2={"apple","mango","kiwi","tomato"}
print(basket1)
print(basket2)

basket1.add("orange")
print(basket1)

common_fruits=basket1.intersection(basket2)
print(common_fruits)

import array as arr
fruits_count=arr.array("i", [3,5,2,4])
fruits_count.insert(1,0)
fruits_count.append(6)

count_of_fruits=fruits_count.count(4)
reverse_fruits=fruits_count.reverse()
print(reverse_fruits)



