class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = set()
        for val in nums:
            if val in result:
                return True
            result.add(val)
        return False