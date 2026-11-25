class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        # naive solution -> search the entire people array, and see if 
        
        # sort and then two pointer
        # if left + right doesn't fit
        # then increment boats for right
        # and then decrement right
        # otherwise, decrement right and increment left  
        # and increment boats for BOTH

        # the idea is that if the first match doesn't fit, then you can't find one that works anyways

        people.sort()

        num_boats = 0
        left, right = 0, len(people) - 1

        while left <= right:
            if people[left] + people[right] <= limit:
                left += 1
                right -= 1
            else:
                right -= 1
            
            num_boats += 1
        
        return num_boats