class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # we want to cut the list in half and keep the sub list that contains the target
        # step one to bisecting is calculating the mid index
            # if odd just take int of the result
            # if even take the result + 1
        # if target is greater than value at mid, 
        # make mid the new left point, and keep end as is
        # else target is less than value at mid
        # make mid the new end point and leave start as is
        # ultimately, val at "mid" should either be target or target not found
        left, right = 0, len(nums) - 1
        while left <= right:
            mid_idx = int((left + right)/2)
            
            if nums[mid_idx] == target:
                return mid_idx
            if target < nums[mid_idx]:
                right = mid_idx - 1
            if target > nums[mid_idx]:
                left = mid_idx + 1
            
        return -1



        # if the target is never found, return -1