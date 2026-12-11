class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        q = deque(range(len(tickets)))
        time = 0
        while tickets[k] > 0:
            tickets[q[0]] -=1
            time +=1
            x = q.popleft()
            if tickets[x] > 0:
                q.append(x)
        return time
        