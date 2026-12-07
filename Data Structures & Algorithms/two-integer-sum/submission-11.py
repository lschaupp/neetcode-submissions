class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Appraoch: Sort array, then subtract from target two pointers
        # right and left. 
        sorted_nums = []
        for i in range(len(nums)):
            sorted_nums.append([nums[i], i])
        sorted_nums.sort()
        print(nums)
        left, right = 0, len(nums) - 1
        while left < right:
            summed = sorted_nums[left][0] + sorted_nums[right][0]
            if summed == target:
                return sorted([sorted_nums[left][1], sorted_nums[right][1]])
            elif summed > target:
                right -= 1
            elif summed < target:
                left += 1
        return []