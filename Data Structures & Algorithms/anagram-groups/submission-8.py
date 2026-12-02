class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # # represent every string by the frequency of its characters
        # # make it as the key (not to be inmutable, convert list/arry to tuple) 
        # # for the hash map 
        # res = defaultdict(list)
        # for s in strs:
        #     count = [0] * 26
        #     for c in s:
        #         count[ord(c) - ord('a')] += 1
        #     # if key not exisit yet, by default this access will insert a deafault 
        #     # empty list
        #     res[tuple(count)].append(s)
        # return list(res.values())

        # not using defaultdict, not that convenient
        res = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            count_key = tuple(count)
            if count_key not in res:
                # initialize 
                res[count_key] = []
            res[count_key].append(s)
        return list(res.values())

        