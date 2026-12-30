// Problem: FAIRPASS
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/FAIRPASS
// Solved on: 2026-12-30T07:29:43.083Z

# cook your dish here
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    if k >= n + 1:
        print("YES")
    else:
        print("NO")