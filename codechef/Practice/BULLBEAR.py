// Problem: BULLBEAR
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/BULLBEAR
// Solved on: 2026-12-15T07:41:37.397Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())

    if y > x:
        print("PROFIT")
    elif y < x:
        print("LOSS")
    else:
        print("NEUTRAL")
