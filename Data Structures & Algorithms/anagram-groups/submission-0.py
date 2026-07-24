class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        grouped = []
        for word in strs:
            flag = 0
            for group in grouped:
                if sorted(group[0]) == sorted(word):
                    group.append(word)
                    flag = 1
                    break
            if flag:
                continue
            grouped.append([word])
        return grouped