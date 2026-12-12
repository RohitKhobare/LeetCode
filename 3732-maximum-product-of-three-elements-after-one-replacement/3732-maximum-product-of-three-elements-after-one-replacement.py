class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        LIMIT = 10**5
        
        # Replacing a 3rd element with +10^5 pairs with either the two largest or two smallest elements.
        # Replacing a 3rd element with -10^5 pairs with the largest and smallest elements.
        # Note: When n == 3, replacing one element leaves the remaining 2 elements, which are
        # always one of (nums[0], nums[1]), (nums[1], nums[2]), or (nums[0], nums[2]).
        return max(
            nums[-1] * nums[-2] * LIMIT,
            nums[0] * nums[1] * LIMIT,
            nums[0] * nums[-1] * (-LIMIT)
        )
