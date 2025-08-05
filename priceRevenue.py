list1 = [10, 20, 30, 40]
list2 = [2, 3, 1, 3]

for i in range(len(list2)):
    for j in range(len(list1)):
        if i == j:
            p = list2[i] * list1[j]
            print(p)
            
    
   
    
