class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for value in strs:
            count = [0] * 26
            for s in value:
                count[ord(s) - ord('a')] += 1
            result[tuple(count)].append(value)
        return list(result.values())