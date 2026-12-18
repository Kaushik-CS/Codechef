// Problem: DNATION
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/DNATION
// Solved on: 2026-12-18T08:26:33.194Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    print(y - x)
