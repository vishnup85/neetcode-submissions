class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.cal = []
        tot = 0
        if not tokens:
            return 0
        for c in tokens:
            if c in ("+", "-", "*", "/"):
                a = self.cal.pop()
                b = self.cal.pop()
                if c == "+":
                    r = a + b
                if c == "-":
                    r = b - a
                if c == "*":
                    r = a * b
                if c == "/":
                    r = int(b / a)
                self.cal.append(r)
                tot += r

            else:
                self.cal.append(int(c))
        return self.cal[-1]


