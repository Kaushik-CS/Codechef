// Problem: CANDIVIDE
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/CANDIVIDE
// Solved on: 2026-12-05T10:06:15.644Z

# cook 
t = int(input())

for _ in range(t):
    n = int(input())

    if n % 3 == 0:
        print("YES")
    else:
        print("NO")