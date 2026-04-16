from datetime import datetime
from functools import reduce

print("Question 1 - List of dictionaries, filter people using lambda function")

people = [
    {"name": "Dhanusriya","age": 24},
    {"name": "Roshan","age": 17},
    {"name": "Suren","age": 30},
    {"name": "John","age": 4},
    {"name": "Prema","age": 50}
]
print("List of people are: ",people)
#filtering age with condition greater than 18
eligible_persons_age = list(filter(lambda person: person["age"] > 18, people))

#Getting the names of the people eligible
eligible_persons_name = list(map(lambda person: person["name"], eligible_persons_age))
print("Eligible people from the dictionary are: ",eligible_persons_name)

print("---------------------------------------------------------------------------------------------------------------")

print("Question 2 - List of numbers , calculate product of all the numbers using reduce function and lambda exp")

numbers = [12, 10, 40, 100]
print("List of numbers: ", numbers)
result = reduce(lambda x, y: x * y, numbers)
print("The product of all the numbers from the list is: ", result)

print("---------------------------------------------------------------------------------------------------------------")

print("Question 3 - List comprehension - list of squares of even numbers")

numbers_list = [2, 48, 5, 34, 101]
print("List of numbers: ", numbers_list)

total = [i*i for i in numbers_list if (lambda n: n % 2 == 0)(i)]

print("List of squares of even numbers from the list: ", total)

print("---------------------------------------------------------------------------------------------------------------")

print("Question 4 - Check if the given string is a number using lambda function")

string_number = "2345678"
serial_no = "Sample"

check_string = lambda x : x.isdigit()

print(string_number, ":",check_string(string_number))
print(serial_no, ":", check_string(serial_no))

print("---------------------------------------------------------------------------------------------------------------")

print("Question 5: Extract year, month, day from datetime object")

date = datetime.now()

extracted_date = lambda x :(x.year, x.month,x.day)
print(extracted_date(date))

print("----------------------------------------------------------------------------------------------------------------")

print("Question 6 - Fibonacci series upto n terms using lambda function")

n = 5

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a = 0
        b = 1
        add_to_result = [a+b]
        for i in range (2, n):
            c = a +b
            add_to_result.append(c)
            a = b
            b = c
        return add_to_result

fib_result = lambda x: fibonacci(x)
print("Fibonacci result: ", fib_result(n))

