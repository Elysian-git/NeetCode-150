# SOLUTION 1
# ------------------ O(N^2) TC ----------- O(N) SC --------

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        ans = [0]*len(temperatures)

        for left in range(len(temperatures)):
            right = left + 1
            while right < len(temperatures):
                if temperatures[right] > temperatures[left]:
                    ans[left] = right-left
                    break
                right += 1
        return ans  


# SOLUTION 2
# ------------------ O(N) TC ----------- O(N) SC --------

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        n = len(temperatures)
        ans = [0] * n
        stack = []

        for l in range(len(temperatures)):
            curr = temperatures[l]
            while stack and curr > temperatures[stack[-1]]:
                ans[stack[-1]] = l - stack[-1]
                stack.pop()
            stack.append(l)
        return ans  
