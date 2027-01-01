class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for value in strs:
            key = tuple(sorted(value))
            if key in result:
                result[key].append(value)
            else:
                result[key] = [value]
        return list(result.values())