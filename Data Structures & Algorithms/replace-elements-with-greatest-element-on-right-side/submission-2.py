class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr) - 1):
            greatest_to_right = arr[i+1]
            for j in range(i+1, len(arr)):
                greatest_to_right = max(greatest_to_right, arr[j])
            arr[i] = greatest_to_right
        arr[-1] = -1
        return arr