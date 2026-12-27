// Problem: AUCTION
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/AUCTION
// Solved on: 2026-12-27T10:38:51.273Z

# cook your dish here

t = int(input())

for _ in range(t):
    a, b, c = map(int, input().split())

    if a > b and a > c:
        print("Alice")
    elif b > a and b > c:
        print("Bob")
    else:
        print("Charlie")
