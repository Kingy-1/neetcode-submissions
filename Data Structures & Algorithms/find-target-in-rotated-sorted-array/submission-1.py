class Solution:
    def search(self, nums: List[int], target: int) -> int:
        ret = -1
        start, end = 0, len(nums) - 1
        last = nums[-1]

        if last == target:
            return end
        elif target > last:
            # search left part of middle monotomic range
            while start <= end:
                mid = (start + end) // 2
                val = nums[mid]

                if val < last or val > target:
                    end = mid - 1
                elif val == target:
                    return mid
                elif val < target:
                    start = mid + 1
        
        # search right part
        else:
            while start <= end:
                mid = (start + end) // 2
                val = nums[mid]
                print(mid, val)

                if val >= last:
                    start = mid + 1
                elif val < target:
                    start = mid + 1
                elif val > target:
                    end = mid - 1
                else:
                    return mid
        
        return -1