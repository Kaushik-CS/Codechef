// Problem: WAITTIME
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/WAITTIME
// Solved on: 2026-12-22T07:02:44.138Z


t = int(input())

for _ in range(t):
    k, x = map(int, input().split())
    print(k * 7 - x)

