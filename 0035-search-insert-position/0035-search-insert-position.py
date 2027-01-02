class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        result = -1
        while(l<=r):
            mid = l+int((r-l)/2)
            if nums[mid] == target:
                return mid
            if nums[mid]<target:
                l = mid + 1
            if nums[mid]>target:
                r = mid - 1
        return l