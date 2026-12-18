class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            count = tuple(sorted(Counter(s).items()))
            groups[count].append(s)

        return list(groups.values())
            
        