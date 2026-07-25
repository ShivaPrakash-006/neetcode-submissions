class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for i in nums:
            freq_dict[i] = freq_dict.get(i, 0) + 1
        freq_lst = sorted(freq_dict.items(), key=lambda x : x[1], reverse=True)
        result = [ x[0] for x in freq_lst[:k] ]
        return result