// Problem: SNDMAX
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/SNDMAX
// Solved on: 2026-12-14T08:10:39.793Z


n = int(input())

for _ in range(n):
    a, b, c = map(int, input().split())
    print(sorted([a, b, c])[1])
