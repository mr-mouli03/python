number = 1432
sum = 1
while number > 0:
  number1 = number // 10 % 10
  number2 = number % 10
  number = number // 10
  sum = sum + number1 ** number2
print(sum)

            
        