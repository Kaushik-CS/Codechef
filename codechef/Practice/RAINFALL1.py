// Problem: RAINFALL1
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/RAINFALL1
// Solved on: 2026-12-26T16:15:34.415Z

# cook your dish here

t = int(input())

for _ in range(t):
    x = int(input())

    if x < 3:
        print("LIGHT")
    elif x < 7:
        print("MODERATE")
    else:
        print("HEAVY")
