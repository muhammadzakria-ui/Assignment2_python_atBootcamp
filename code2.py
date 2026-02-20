# name muhammad zakria 
# assignment 2

# question 1
# for i in range(1, 11):
#     print(i)

# question 2
# for i in range(2, 20):
#     if i % 2 == 0:
#         print(i)


# question 3
# str1 = "python"
# for char in str1:
#     print(char)

# question 4    
# for i in range(5, 0, -1):
#     print(i)

# question 5
# num=1
# while num <= 5:
#     print(num)
#     num += 1

# question 6
# def helloPython():
#     print("Hello, Python!") 

# helloPython()

# question 7
# def sum(a):
#     return a 
# print(sum(5))

# question 8
# def sum(a, b):
#     return a + b
# print(sum(5, 10))

# question 9    
# def checkEvenOdd(n):
#     if n%2 == 0:
#         print("even")
#     else:
#         print("odd")

# checkEvenOdd(5)

# question 10
# def printNumbers(n):
#     for i in range(1, n + 1):
#         print(i)

# printNumbers(5)


# MINI PROJECT
def printTable(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

num = int(input("Enter a number to print its multiplication table: "))
printTable(num)