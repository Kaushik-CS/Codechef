// Problem: CHAIRS_
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/CHAIRS_
// Solved on: 2026-12-17T06:16:31.984Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    print(max(0, x - y))
