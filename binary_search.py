"""
Binary Search - Compare naive search vs binary search performance
Demonstrates the efficiency of divide and conquer algorithm
"""

import random
import time


def naive_search(l, target):
    """
    Naive linear search - scan entire list sequentially
    Time complexity: O(n)
    
    Args:
        l: Sorted list to search
        target: Value to find
    
    Returns:
        Index of target if found, -1 otherwise
    """
    for i in range(len(l)):
        if l[i] == target:
            return i
    return -1


def binary_search(l, target, low=None, high=None):
    """
    Binary search using divide and conquer
    Time complexity: O(log n)
    
    Args:
        l: Sorted list to search
        target: Value to find
        low: Lower bound index (optional)
        high: Upper bound index (optional)
    
    Returns:
        Index of target if found, -1 otherwise
    """
    # Initialize bounds if not provided
    if low is None:
        low = 0
    if high is None:
        high = len(l) - 1

    # Base case: target not found
    if high < low:
        return -1

    # Find the midpoint
    midpoint = (low + high) // 2

    # Check if midpoint is the target
    if l[midpoint] == target:
        return midpoint
    # Target is in the left half
    elif target < l[midpoint]:
        return binary_search(l, target, low, midpoint - 1)
    # Target is in the right half
    else:
        return binary_search(l, target, midpoint + 1, high)


if __name__ == '__main__':
    # Build a sorted list of 10000 random numbers
    length = 10000
    sorted_list = set()
    
    while len(sorted_list) < length:
        sorted_list.add(random.randint(-3 * length, 3 * length))
    
    sorted_list = sorted(list(sorted_list))
    
    # Test naive search
    start = time.time()
    for target in sorted_list:
        naive_search(sorted_list, target)
    end = time.time()
    print("Naive search time:", (end - start), "seconds")
    
    # Test binary search
    start = time.time()
    for target in sorted_list:
        binary_search(sorted_list, target)
    end = time.time()
    print("Binary search time:", (end - start), "seconds")
