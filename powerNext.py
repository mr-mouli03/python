number = '1234'
def getPower(number1, number2):
        return number1 ** number2
print(len(number),len(number) - 1)
def setNumber(number):
    
    for i in range(len(number)):
            i = 0 
            sum = 0
            while True:
                number1 = number[i]
                number2 = number[i + 1]
                # print(number1)
                # print(number2)
                i = i + 1
                sum = sum + getPower(int(number1), int(number2))
                return sum

a = setNumber(number)
print(a)
           
# print('mouli')
            
        