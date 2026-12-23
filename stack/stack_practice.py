# class Solution:
#     def isValid(self, s: str) -> bool:
#         stack = []
#         map_parentheses = {')' : '(', ']' : '[', '}' : '{'}

#         for p in s:
#             if p in map_parentheses:
#                 if stack and stack[-1] == map_parentheses[p]:
#                     stack.pop()
#                 else:
#                     return False
#             else:
#                 stack.append(p)
                
#         return True

# if __name__ == "__main__":
#     obj = Solution()
#     s = '(()(()))'
#     print(obj.isValid(s))


# 1. Reverse an array
arr = [1,2,3,4,5]
stack = []

for num in arr:
    stack.append(num)

res = []
while stack:
    res.append(stack.pop())
print(res)


# 2. reverse a string
s = 'hello'
stack = []

for ch in s:
    stack.append(ch)

res = []
while stack:
    res.append(stack.pop())
print("".join(res))


# 3. Valid Parenthesis
s = '([)]'
valid_pairs = {
    ')':'(',
    '}':'{',
    ']':'['
}

stack = []

for brac in s:
    if brac in valid_pairs:
        if stack and stack[-1] == valid_pairs[brac]:
            stack.pop()
        else:
            print("False")
            break
    else:
        stack.append(brac)
else:
    print(len(stack) == 0)


# 4. Remove adjacent duplicate characters repeatedly
s = 'abbaca'
stack = []

for ch in s:
    if stack and stack[-1] == ch:
        stack.pop()
    else:
        stack.append(ch)

print("".join(stack))


# 5. find the next greater element to its right
arr = [2, 1, 5, 3, 4]
stack = []
res = [-1] * len(arr)

for num in range(len(arr)):

    while stack and stack[-1] <= arr[num]:
        stack.pop()

    if stack:
        res[num] = stack[-1]
    else:
        stack.append(arr[num])

print(res)


# 6. Stock span
prices = [100, 80, 60, 70, 60, 75, 85]
stack = []
res = []

for price in prices:
    span = 1

    while stack and stack[-1][0] <= price:
        prev_price, prev_span = stack.pop()
        span += prev_span

    stack.append((price, span))
    res.append(span)

print("Stock span:",res)


# 7. Min Stack
class Solution:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value):
        self.stack.append(value)

        if not self.minStack or value <= self.minStack[-1]:
            self.minStack.append(value)

    def pop(self):
        value = self.stack.pop()

        if value == self.stack[-1]:
            self.stack.pop()

    def top(self):
        if not self.stack:
            return None
        return self.stack[-1]

    def getMin(self):
        if not self.minStack:
            return None
        return self.minStack[-1]


# 8. Evaluate Reverse Polish Notation
tokens = ["2", "1", "+", "3", "*"]
stack = []

for c in tokens:
    if c == "+":
        stack.append(stack.pop() + stack.pop())
    elif c == "*":
        a, b = stack.pop(), stack.pop()
        stack.append(b * a)
    elif c == "-":
        a, b = stack.pop(), stack.pop()
        stack.append(b-a)
    elif c == "/":
        a, b = stack.pop(), stack.pop()
        stack.append(int(float(b)/a))
    else:
        stack.append(int(c))


# 9. Daily Temperatures
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
stack = []
res = [0] * len(temperatures)

for i, temp in enumerate(temperatures):

    while stack and stack[-1][1] < temp:
        prev_i, prev_temp = stack.pop()
        res[prev_i] = i - prev_i

    stack.append((i, temp))

print("temperatues:",res)


# 10. Largest rectangle in histogram
heights = [2, 1, 5, 6, 2, 3]
stack = []
max_area = 0


for idx, h in enumerate(heights):

    while stack and heights[stack[-1]] > h:
        height_idx = stack.pop()
        height = heights[height_idx]

        right = idx
        left = stack[-1] if stack else -1
        
        width = right - left - 1
        area = height * width
        max_area = max(max_area, area)

    stack.append(idx)

n = len(heights)
while stack:
    height_idx = stack.pop()
    height = heights[height_idx]

    right = n
    left = stack[-1] if stack else -1
        
    width = right - left - 1
    area = height * width
    max_area = max(max_area, area)

print(max_area)


# 11. Backspace String Compare
s = "y#fo##f"
t = "y#f#o##f"

stack_s = []
stack_t = []

for ch in s:
    if ch == "#":
        if stack_s:
            stack_s.pop()
    else:
        stack_s.append(ch)

for ch in t:
    if ch == "#":
        if stack_t:
            stack_t.pop()
    else:
        stack_t.append(ch)

print(stack_s == stack_t)


strs = "hello world"
res = []
for s in strs:
    res.append(str(len(s)))
    res.append("#")
    res.append(s)
print("".join(res))


strs = "1#h1#e1#l1#l1#o1# 1#w1#o1#r1#l1#d"
result = []
i = 0

while i < len(strs):
    j = i
    while s[j] != '#':
        j += 1
    length = int(strs[i:j])
    i = j + 1
    j = i + length
    result.append(strs[i:j])
    i = j
print(result)


s = "(()"
res = 0
stack = [-1]

for i, ch in enumerate(s):
    if ch == '(':
        stack.append(i)
    else:
        stack.pop()

        if not stack:
            stack.append(i)
        else:
            res = max(res, i - stack[-1])
        
print(res)