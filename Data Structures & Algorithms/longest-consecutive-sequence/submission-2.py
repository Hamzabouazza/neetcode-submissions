class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        arr = sorted(set(nums))
        seq, longest = 1, 1

        for i in range(len(arr) - 1):
            if arr[i + 1] == arr[i] + 1:
                seq += 1
            else:
                longest = max(longest, seq)
                seq = 1
        longest = max(longest, seq)

        return longest