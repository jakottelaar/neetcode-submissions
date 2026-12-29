class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_table = {}

        for i, v in enumerate(nums):
            difference = target - v

            if difference in hash_table:
                return [hash_table[difference], i]

            hash_table[v] = i