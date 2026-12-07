// Problem: PAR2
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/PAR2
// Solved on: 2026-12-07T05:02:01.843Z


T = int(input())

for _ in range(T):
    N = int(input())

    if N % 2 == 0:
        print("Yes")
    else:
        print("No")
