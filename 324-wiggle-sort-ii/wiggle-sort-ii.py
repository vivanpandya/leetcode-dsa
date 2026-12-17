class Solution:
    def wiggleSort(self, nums):
        nums.sort()

        n = len(nums)
        mid = (n + 1) // 2

        smaller = nums[:mid][::-1]
        larger = nums[mid:][::-1]

        nums[::2] = smaller
        nums[1::2] = larger