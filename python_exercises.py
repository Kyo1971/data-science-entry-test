# ============================================================
# Q1 - swap
# ============================================================

def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check that both are numeric (int or float)
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # swap x and y
    x1=x
    y1=y
    x=y1
    y=x1

    print(x, y)


# Task 2 - Invoke the function "swap"
print(swap("Apple", 10))  
swap(9, 17)               


# ============================================================
# Q2 - find_and_replace
# ============================================================

def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val)
      in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    # lst must be a list
    if not isinstance(lst, list):
        return -1

    # replace all occurrences of find_val with replace_val
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val

    return lst


# Task 2 - Invoke the function "find_and_replace"
print(find_and_replace([1, 2, 3, 4, 2, 2], 2, 5))                  
print(find_and_replace(["apple", "banana", "apple"], "apple", "orange"))  


# ============================================================
# Q3 - update_dictionary
# ============================================================

def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # If the key already exists, print its original value first
    if key in dct:
        print(dct[key])

    # Add the new pair, or update the existing key's value
    dct[key] = value

    return dct


# Task 2 - Invoke the function "update_dictionary"
print(update_dictionary({}, "name", "Alice"))    
print(update_dictionary({"age": 25}, "age", 26))  


# ============================================================
# Q4 - string_reverse
# ============================================================

def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # s must be a string
    if not isinstance(s, str):
        return -1

    # reverse the string
    return s[::-1]


# Task 2 - Invoke the function "string_reverse"
print(string_reverse("Hello World"))  
print(string_reverse("Python"))       


# ============================================================
# Q5 - check_divisibility
# ============================================================

def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # Both num and divisor must be numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return -1

    # check divisibility
    return num % divisor == 0


# Task 2 - Invoke the function "check_divisibility"
print(check_divisibility(10, 2))   # True
print(check_divisibility(7, 3))    # False


# ============================================================
# Q6 - find_first_negative
# ============================================================

def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    i = 0
    while i < len(lst):
        if lst[i] < 0:
            return lst[i]      # found one -> return immediately
        i += 1                 # move to the next index

    return "No negatives"      # loop finished, none found


# Task 2 - Invoke the function "find_first_negative"
print(find_first_negative([3, 5, -1, 7, -2, 8]))  
print(find_first_negative([2, 10, 7, 0]))         


# ============================================================
# Q7 - Car class
# ============================================================

class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        print(self.year, self.make, self.model)


# Task 2 - Create an instance and call describe_car
my_car = Car("Toyota", "Corolla", 2020)
my_car.describe_car()  