# 1. first is to create a empty list with the name my_list
my_list = []

# 2. Append the list with this elements 10,20,30,40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# 3. insert 15 in 2nd place
my_list.insert(1, 15)

# 4. we extend the list with 50, 60 and 70
my_list.extend([50, 60, 70])

# 5. we remove the last element in the list
my_list.pop()

# 6. we sort the list from smallest to largest
my_list.sort()

# 7. we find and print the index of the value of 30 on the listS
index_30 = my_list.index(30)
print("The index of 30 is", index_30)