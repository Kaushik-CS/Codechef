// Problem: READPAGES
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/READPAGES
// Solved on: 2026-12-31T07:08:14.077Z


t = int(input())

for _ in range(t):
    n, x, y = map(int, input().split())

    if x * y >= n:
        print("YES")
    else:
        print("NO")
