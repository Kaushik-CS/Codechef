// Problem: SUMM
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/SUMM
// Solved on: 2026-12-19T08:19:47.396Z


t = int(input())

for _ in range(t):
    a, b, c = map(int, input().split())

    if a + b == c:
        print("YES")
    else:
        print("NO")
