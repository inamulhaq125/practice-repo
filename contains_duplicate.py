class Solution(object):
    def containsDuplicate(self, nums):
        n = len(nums)

        for i in xrange(n):
            for j in xrange(i + 1, n):
                if nums[i] == nums[j]:
                    return True

        return False
