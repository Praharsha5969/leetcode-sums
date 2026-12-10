class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        n = len(temperatures)
        wait_days = [0] * n
        st = []
        for i in range(n):
            while st and  temperatures[i] > temperatures[st[-1]]:
                wait_days[st[-1]]=i-st[-1]
                st.pop()
            st.append(i)
        return wait_days

        