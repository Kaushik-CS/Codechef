// Problem: MVR
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/MVR
// Solved on: 2026-12-21T05:40:39.185Z


A, B, X, Y = map(int, input().split())

messi = 2 * A + B
ronaldo = 2 * X + Y

if messi > ronaldo:
    print("Messi")
elif ronaldo > messi:
    print("Ronaldo")
else:
    print("Equal")
