def contains_duplicate(nums):
    """
    Given an integer array, return True if any value appears at least twice 
    in the array, and return False if every element is distinct.
    
    Args:
        nums: List of integers
        
    Returns:
        True if any value appears at least twice, False otherwise
    """
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


# Test cases
if __name__ == "__main__":
    # Test case 1: Array with duplicates
    print(contains_duplicate([1, 2, 3, 1]))  # Expected: True
    
    # Test case 2: Array with all distinct elements
    print(contains_duplicate([1, 2, 3, 4]))  # Expected: False
    
    # Test case 3: Empty array
    print(contains_duplicate([]))  # Expected: False
    
    # Test case 4: Single element
    print(contains_duplicate([1]))  # Expected: False
    
    # Test case 5: Duplicates at the end
    print(contains_duplicate([1, 2, 3, 2]))  # Expected: True
    
    # Test case 6: All same elements
    print(contains_duplicate([1, 1, 1]))  # Expected: True
