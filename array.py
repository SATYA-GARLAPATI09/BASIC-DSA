import sys
list1 =[]
print(sys.getsizeof(list1))
for i in range ( 12):
    cap = sys.getsizeof(list1)
    list1.append(i)
    print(list1)
print(sys.getsizeof(list1)-56)

#insetion pf elements in middle
list1.insert(0,3)
print(sys.getsizeof(list1)-56)

#removing of elelments
list1.pop()
print(list1)
list1.pop(5)
print(list1)
print(sys.getsizeof(list1)-56)
list1.insert(0,3)
print(list1)
# searching in list
for i in range(len(list1)):
    if list1[i] == 3:
        print("Element found at index:", i)
        break
print(sys.getsizeof(list1)-56)
print(sys.getsizeof(list1)-56)
