import threading
import math

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_numbers(numbers):
    print("Prime Numbers:")
    for num in numbers:
        if is_prime(num):
            print(num, end=" ")
    print()

def non_prime_numbers(numbers):
    print("Non-Prime Numbers:")
    for num in numbers:
        if not is_prime(num):
            print(num, end=" ")
    print()

numbers = list(map(int, input("Enter integers separated by space: ").split()))

t1=threading.Thread(target=prime_numbers, args=(numbers,))
t2=threading.Thread(target=non_prime_numbers, args=(numbers,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads have finished execution.")