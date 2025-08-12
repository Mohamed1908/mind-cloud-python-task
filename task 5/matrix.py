# make sure to that every line of input is same as number as M (spaces count as characters)
import re

# Step 1: Input
n, m = map(int, input().split())
matrix = [input() for _ in range(n)]

# Step 2: Read column by column
decoded = ''.join(matrix[row][col] for col in range(m) for row in range(n))

# Step 3: Replace unwanted sequences

cleaned = re.sub(r'(?<=\w)[^a-zA-Z0-9]+(?=\w)', ' ', decoded)

# Step 4: Output
print(cleaned)
