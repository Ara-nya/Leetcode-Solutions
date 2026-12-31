class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        ans = []
        combin = []

        self.getAllCombinations(candidates, 0, target, ans, combin)

        return ans

    def getAllCombinations(self, arr: list[int], idx: int, tar: int, ans: list[list[int]], combin: list[int]):
        if tar == 0:
            ans.append(combin.copy())
            return

        if idx == len(arr) or tar < 0:
            return
        
        if arr[idx] > tar:
            return

        #include
        combin.append(arr[idx])
        self.getAllCombinations(arr, idx + 1, tar - arr[idx], ans, combin)
        combin.pop()

        #exclude
        next_idx = idx + 1
        while next_idx < len(arr) and arr[next_idx] == arr[idx]:
            next_idx += 1
        self.getAllCombinations(arr, next_idx, tar, ans, combin)