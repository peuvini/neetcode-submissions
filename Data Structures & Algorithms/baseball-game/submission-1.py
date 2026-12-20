class Solution:
    def calPoints(self, operations: List[str]) -> int:
        list = []
        for i in operations:
            if i == "+":
                list.append(list[-1] + list[-2])
            elif i == "D":
                value = list[-1] * 2
                list.append(value)
            elif i == "C":
                list.pop()
            else:
                list.append(int(i))
        return sum(list)