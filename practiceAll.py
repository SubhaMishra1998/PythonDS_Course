# from packages.maths import *

# n = int(input("number: "))

# try:
#     res = 10 % n  # or 10 / n if you want division
#     print(res)
# except ZeroDivisionError:
#     print(f"Cannot divide by {n}")
# finally:
#     print(f"Attempted to divide by {n}")
# obj1 = {
#     "name": "Subha",
#     "Age": 12
#     }

# print(type(obj1))

# import copy

# shal = copy.copy(obj1)
# dep = copy.deepcopy(obj1)


# shal["caste"] = "Branhmin"
# dep["caste"] = "Human"

# print(shal,dep)


# with open("./test.txt","r") as f:
#     data = f.read()


# ls = [1,4,6,7,8,9]
# target = 9
# for i in range(len(ls)):
#     if ls[i] == target:
#         print(i)
#     print()


def linear_search(arr,target):
    low = 0
    high = len(arr)-1
    while low<= high:
        mid = low+high//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid +1
        else:
            high = mid -1
        
    return -1

a = [2,3,342,11,23,44,324,55,6,3,23]
a.sort()
target = 23
print(linear_search(a,target))