class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def backtracking(i, path, total):
            if i == len(nums):
                return
            if total == target:
                res.append(path.copy())
                return
            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    return
                path.append(nums[j])
                backtracking(j, path, total + nums[j])
                path.pop()
        backtracking(0,[],0)
        return res
            