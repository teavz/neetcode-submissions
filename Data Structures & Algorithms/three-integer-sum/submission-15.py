class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = []
        nums.sort()

        for i, a in enumerate(nums):
            l = i+1
            r = len(nums)-1
            if a > 0:
                break
            if i > 0 and a == nums[i-1]:
                continue
            while l < r:
                sum3 = a + nums[l] + nums[r]
                if sum3 > 0:
                    r -= 1
                elif sum3 < 0:
                    l +=1
                else:
                    out.append([nums[l], a, nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l -1] and l < r:
                        l+=1
        return out