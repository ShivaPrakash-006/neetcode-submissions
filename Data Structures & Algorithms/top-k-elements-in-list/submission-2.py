class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        freq_list = [[] for _ in range(len(nums)+1)]
        for i in nums:
            freq_dict[i] = freq_dict.get(i, 0) + 1
        for i, j in freq_dict.items():
            freq_list[j].append(i)
        soln = []
        for i in freq_list[::-1]:
            if i:
                soln.extend(i)
            if len(soln) >= k:
                break
        return soln[:k]
