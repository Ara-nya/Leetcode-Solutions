class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        combin = []

        self.getAllCombinations(candidates, 0, target, ans, combin)

        return ans

    def getAllCombinations(self, arr: list[int], idx: int, tar: int, ans: list[list[int]], combin: list[int]):
        if idx == len(arr) or tar < 0:
            return
        
        if tar == 0:
            ans.append(combin.copy())
            return

        combin.append(arr[idx])
        # single
        # self.getAllCombinations(arr, idx + 1, tar - arr[idx], ans, combin)
        # multiple
        self.getAllCombinations(arr, idx, tar - arr[idx], ans, combin)
        combin.pop()
        #exclude
        self.getAllCombinations(arr, idx + 1, tar, ans, combin)