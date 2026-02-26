def three_sum_closest(nums, target):
    nums.sort()
    closest_sum = nums[0] + nums[1] + nums[2]

    for i in range(len(nums) - 2):
        left = i + 1
        right = len(nums) - 1

        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]

            if abs(current_sum - target) < abs(closest_sum - target):
                closest_sum = current_sum

            if current_sum < target:
                left += 1
            elif current_sum > target:
                right -= 1
            else:
                return current_sum

    return closest_sum


# Example 1
nums1 = [-1, 2, 1, -4]
target1 = 1
print(f"Example 1: {three_sum_closest(nums1, target1)}")  # Expected: 2

# Example 2
nums2 = [0, 0, 0]
target2 = 1
print(f"Example 2: {three_sum_closest(nums2, target2)}")  # Expected: 0
