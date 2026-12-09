// Problem: CNTWRD
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/CNTWRD
// Solved on: 2026-12-09T06:31:57.970Z


T = int(input())

for _ in range(T):
    N, M = map(int, input().split())
    print(N * M)
