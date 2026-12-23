class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) -1

        while left < right:
            CurSum = numbers[left] + numbers[right]
            if CurSum > target:
                right -= 1
            elif CurSum < target:
                left += 1
            elif CurSum == target:
                return [left + 1, right + 1]

            
            
