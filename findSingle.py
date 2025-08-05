list = [1, 2, 3, 4, 5, 1, 2, 4, 5, 7]
# nonDuplicate = [x for x in list if list.count(x) == 1]
# print(nonDuplicate)
for x in list:
    if list.count(x) == 1:
        print(x)
