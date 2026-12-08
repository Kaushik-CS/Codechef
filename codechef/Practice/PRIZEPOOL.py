// Problem: PRIZEPOOL
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/PRIZEPOOL
// Solved on: 2026-12-08T10:16:26.009Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())

    total = (10 * x) + (90 * y)

    print(total)
