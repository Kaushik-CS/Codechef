// Problem: MANAPTS
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/MANAPTS
// Solved on: 2026-12-25T09:25:52.939Z


t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    print(y // x)
