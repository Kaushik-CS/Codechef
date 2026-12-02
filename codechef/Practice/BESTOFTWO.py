// Problem: BESTOFTWO
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/BESTOFTWO
// Solved on: 2026-12-02T14:36:58.763Z

# cook your dish here

t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    print(max(x, y))
