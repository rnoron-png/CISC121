# MinAbsSumOfTwo - find the smallest |A[P] + A[Q]| (P and Q can be the same position)

def solution(A):
    sorted_A = sorted(A)

    # one pointer starts at the smallest value, the other at the largest
    left = 0
    right = len(sorted_A) - 1
    smallest = abs(sorted_A[left] + sorted_A[right])

    # move the pointers toward each other (they can meet, since P and Q can be equal)
    while left <= right:
        total = sorted_A[left] + sorted_A[right]
        if abs(total) < smallest:
            smallest = abs(total)

        # sum too big: try a smaller right value, sum too small: try a bigger left value
        if total > 0:
            right = right - 1
        elif total < 0:
            left = left + 1
        else:
            return 0

    return smallest


# test cases (first two are the Codility examples)
print(solution([1, 4, -3]))
print(solution([-8, 4, 5, -10, 3]))
print(solution([5]))
print(solution([-7, 3, 7]))
