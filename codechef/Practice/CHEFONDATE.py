// Problem: CHEFONDATE
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/CHEFONDATE
// Solved on: 2026-12-06T10:17:26.627Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())

    if x >= y:
        print("YES")
    else:
        print("NO")
