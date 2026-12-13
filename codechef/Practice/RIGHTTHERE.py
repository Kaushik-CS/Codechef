// Problem: RIGHTTHERE
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/RIGHTTHERE
// Solved on: 2026-12-13T15:20:04.314Z


t = int(input())

for _ in range(t):
    n, x = map(int, input().split())

    if n <= x:
        print("YES")
    else:
        print("NO")
