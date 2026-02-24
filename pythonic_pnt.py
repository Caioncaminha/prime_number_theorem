# Pythonic Prime Number Theorem + Helper Functions
# receives 2 args
# return the AP number (7, 37, 67 -> AP Number = 30) and the max length until a non-prime number

import time

def is_prime(n):
    """
    Checks if a number is prime using an optimized trial division method.
    1. Handles trivial cases (n <= 3).
    2. Checks for divisibility by 2 and 3.
    3. Uses the 6k ± 1 optimization for further checks up to sqrt(n).
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
    

def prime_ap_pythonic(first, second):
    # Find AP of primes starting with two primes.
    if not (is_prime(first) and is_prime(second)):
        print(f"Error: Both numbers must be prime.")
        return None
    
    ap = second - first
    current = second + ap
    length = 2
    
    while is_prime(current): # Check if the current number in the AP sequence is prime
        length += 1
        current += ap
    
    return ap, length


# User input
if __name__ == "__main__":
    print("Prime Number Theorem - Arithmetic Progression Finder")
    print("-" * 52)
    
    try:
        first = int(input("Enter the first prime number: "))
        second = int(input("Enter the second prime number: "))
        
        start_time = time.perf_counter() # Record start time
        
        result = prime_ap_pythonic(first, second)
        
        end_time = time.perf_counter() # Record end time
        
        if result:
            ap, length = result
            print(f"\nAP Number: {ap}")
            print(f"Total length of AP sequence: {length}")
            
            # Print the duration
            print(f"Computation took: {end_time - start_time:.6f} seconds")
    except ValueError:
        print("Error: Please enter valid integers.")
