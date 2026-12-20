import heapq

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        temp = []

        for a, b in zip(position, speed):
            temp.append((a, b))
        
        temp.sort(reverse=True)
        counter = 1
        slowest = (target - temp[0][0]) / temp[0][1]
        
        for pos, speed in temp:
            time = (target - pos) / speed

            if slowest < time:
                counter += 1
                slowest = time

        return counter