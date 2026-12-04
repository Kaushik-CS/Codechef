// Problem: MINHEIGHT
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/MINHEIGHT
// Solved on: 2026-12-04T10:05:53.351Z

# cook your dish here

t = int(input())

for _ in range(t):
    x, h = map(int, input().split())
    print("YES" if x >= h else "NO")
