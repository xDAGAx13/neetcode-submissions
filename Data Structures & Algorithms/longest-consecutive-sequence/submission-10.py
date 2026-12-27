class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myset = set(nums)
        maxLength = 0
        for num in myset:
            if not num-1 in myset:
                curr = num
                length = 1
                while curr+1 in myset:
                    curr+=1
                    length+=1
                maxLength = max(length, maxLength)
        return maxLength

        