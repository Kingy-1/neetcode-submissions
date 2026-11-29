class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Minimum value is first part of the sorted end

        start, end = 0, len(nums) - 1
        ret = nums[0]
        last = nums[end]

        while start <= end:
            mid = (start + end) // 2
            val = nums[mid]

            if val <= last:
                ret = nums[mid]
                end = mid - 1
            else:
                start = mid + 1
        
        return ret