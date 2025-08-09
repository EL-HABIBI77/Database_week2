"# Database_week2" 
# List Assignment in Python

## 📌 Description
This project demonstrates basic **Python list operations** such as creating a list, adding elements, inserting, extending, removing, sorting, and finding the index of an element.

## 🛠️ Features
The program performs the following steps:
1. Creates an empty list called `my_list`.
2. Appends the elements `10`, `20`, `30`, and `40` to the list.
3. Inserts the value `15` in the second position.
4. Extends the list with `[50, 60, 70]`.
5. Removes the last element from the list.
6. Sorts the list in ascending order.
7. Finds and prints the index of the value `30`.

## 📜 Code
```python
# 1. first is to create an empty list with the name my_list
my_list = []

# 2. Append the list with these elements: 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# 3. Insert 15 in the 2nd place
my_list.insert(1, 15)

# 4. Extend the list with 50, 60, and 70
my_list.extend([50, 60, 70])

# 5. Remove the last element in the list
my_list.pop()

# 6. Sort the list from smallest to largest
my_list.sort()

# 7. Find and print the index of the value 30
index_30 = my_list.index(30)
print("The index of 30 is", index_30)
