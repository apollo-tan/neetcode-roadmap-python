class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # HashMap Method: Cache the current value, followed by its index
        # This allows O(1) index lookup given a particular num

        # Step 1: Create the HashMap
        # Use dictionary comprenhension!
        num_map = {num: index for index, num in enumerate(nums)}

        # num_map = {}
        # for index, num in enumerate(nums):
        #     num_map[num] =  index

        # Step 2: second pass, find complement
        for i, num in enumerate(nums):
            diff = target - num # basically if diff is inside, means complement is present
            if diff in num_map and num_map[diff] != i:
                return [i, num_map[diff]]