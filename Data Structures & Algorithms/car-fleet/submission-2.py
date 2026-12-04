class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        st = []
        cars = list(zip(position, speed))
        cars.sort(reverse=True)


        for i in cars:
            time = (target - i[0])/i[1]
            st.append (time)
            if len(st)>=2 and st[-1]<=st[-2]:
                st.pop()

        return len(st)