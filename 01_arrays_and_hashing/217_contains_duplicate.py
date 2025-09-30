from typing import List

#region Solution 1 - Use HashSet to track seen
'''
Time Complexity: O(n)
Space Complexity: O(n)

Due to possibility of early termination, we must use Big O and not Big Theta
to denote our complexities.
'''
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # just use a hashset
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False

#endregion
#region Solution 2 - Genius Set-length Check
'''
Another way to do this (inspired by niits) is to use the set constructor.

Pros: Cleaner code, do away with for loop syntax
Cons: No early termination, so code is slower on average
'''
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums_set = set(nums) # creates a set with contents of iterable `nums` excluding duplicates
        return len(nums_set) < len(nums) # if nums_set has less items than nums, means there's duplicates
#endregion
