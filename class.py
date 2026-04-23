##n = int(input("Enter number of terms: "))
##
##a = 0
##b = 1
##
##print("Fibonacci Series:")
##for i in range(n):
##    print(a, end=" ")
##    c = a + b
##    a = b
##    b = c

##
##
##num = int(input("Enter a number: "))
##
##temp = num
##n = len(str(num))       
##sum = 0
##
##while temp > 0:
##    digit = temp % 10      
##    sum += digit ** n   
##    temp //= 10         
##if sum == num:
##    print("Armstrong Number")
##else:
##    print("Not Armstrong")

##
##a,b = int(input("Enter first number: "))#a = 5
##b = int(input("Enter second number: "))#b = 3
##
##a = a + b  #a=5+3
##b = a - b  #b=8-5
##a = a - b  #a=8-3
##
##print("After swapping:")
##print("a =","b =", b, a)   
###print("b =", b)
##
##
### Count Words in Sentence
##sentence = input("Enter a sentence: ")
##words = sentence.split()   
##print("Number of words:", len(words))

##
##year = int(input("Enter year: "))
##if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
##    print("Leap Year")
##else:
##    print("Not Leap Year")

# Find Maximum Without max()
##
##numbers = [10, 25, 5, 40, 15]
##maximum = numbers[0]   
##for num in numbers:
##    if num > maximum:
##        maximum = num
##print("Maximum value:", maximum)


##
##text = input("Enter a string: ")
##reverse = ""
##for char in text:
##    reverse = char + reverse
##if text == reverse:
##    print("Palindrome")
##else:
##    print("Not Palindrome")

text = input("Enter a string: ")

upper = 0
lower = 0
digits = 0
for char in text:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
    elif char.isdigit():
        digits += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
    
