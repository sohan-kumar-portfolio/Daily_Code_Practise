class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        box = defaultdict(list)
        for word in strs:
           sort = tuple(sorted(word))
           box[sort].append(word)
        return list(box.values())
            