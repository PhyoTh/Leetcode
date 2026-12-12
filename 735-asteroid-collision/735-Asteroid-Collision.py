class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for asteroid in asteroids: 
            gone = False
            if asteroid < 0:
                while stack:
                    if stack[-1] < 0:
                        break

                    if stack[-1] > abs(asteroid):
                        gone = True
                        break
                    elif stack[-1] < abs(asteroid):
                        stack.pop()
                    else:
                        stack.pop()
                        gone = True
                        break
            if not gone:
                stack.append(asteroid)
        
        return stack