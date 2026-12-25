class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for c in word:
                counts[ord(c) - ord('a')] += 1
            if tuple(counts) in res:
                res[tuple(counts)].append(word)
            else:
                res[tuple(counts)] = [word]
        return [res[x] for x in res]
