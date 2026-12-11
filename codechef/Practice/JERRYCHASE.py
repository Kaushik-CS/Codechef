// Problem: JERRYCHASE
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/JERRYCHASE
// Solved on: 2026-12-11T03:45:29.911Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())

    if y > x:
        print("YES")
    else:
        print("NO")
