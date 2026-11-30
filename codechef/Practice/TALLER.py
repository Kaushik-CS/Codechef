// Problem: TALLER
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/TALLER
// Solved on: 2026-11-30T16:05:59.912Z

# cook your dish here

t = int(input())

for _ in range(t):
    x, y = map(int, input().split())

    if x > y:
        print("A")
    else:
        print("B")
