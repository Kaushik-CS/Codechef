// Problem: FOURTICKETS
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/FOURTICKETS
// Solved on: 2026-12-16T07:44:14.236Z


t = int(input())

for _ in range(t):
    x = int(input())

    if 4 * x <= 1000:
        print("YES")
    else:
        print("NO")
