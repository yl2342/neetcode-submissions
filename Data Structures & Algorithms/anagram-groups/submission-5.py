class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # represent every string by the frequency of its characters
        # make it as the key (not to be inmutable, convert list/arry to tuple) 
        # for the hash map 
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())

        