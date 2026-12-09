class Solution(object):
    def maximumGap(self, nums):
        n = len(nums)

        if n < 2:
            return 0

        minimum = min(nums)
        maximum = max(nums)

        if minimum == maximum:
            return 0

        bucket_size = (maximum - minimum + n - 2) // (n - 1)
        bucket_count = (maximum - minimum) // bucket_size + 1

        bucket_min = [float('inf')] * bucket_count
        bucket_max = [float('-inf')] * bucket_count

        for num in nums:
            index = (num - minimum) // bucket_size

            bucket_min[index] = min(bucket_min[index], num)
            bucket_max[index] = max(bucket_max[index], num)

        max_gap = 0
        previous_max = minimum

        for i in range(bucket_count):
            if bucket_min[i] == float('inf'):
                continue

            gap = bucket_min[i] - previous_max
            max_gap = max(max_gap, gap)

            previous_max = bucket_max[i]

        return max_gap