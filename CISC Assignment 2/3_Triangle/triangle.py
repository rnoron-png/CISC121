# Triangle - return 1 if any three values in A can form a triangle, otherwise 0

def solution(A):
    # sort so only values next to each other need to be checked
    sorted_A = sorted(A)

    # for sorted values a <= b <= c, they form a triangle if a + b > c
    for i in range(len(sorted_A) - 2):
        if sorted_A[i] + sorted_A[i + 1] > sorted_A[i + 2]:
            return 1

    return 0


# test cases (first two are the Codility examples)
print(solution([10, 2, 5, 1, 8, 20]))
print(solution([10, 50, 5, 1]))
print(solution([1, 1, 2]))
print(solution([5, 5, 5]))
