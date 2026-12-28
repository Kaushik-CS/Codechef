// Problem: FINE
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/FINE
// Solved on: 2026-12-28T13:00:33.819Z


t = int(input())

for _ in range(t):
    x = int(input())

    if x <= 70:
        print(0)
    elif x <= 100:
        print(500)
    else:
        print(2000)
