# MaxProductOfThree - find the largest product of any three values in A

def solution(A):
    # sort so the biggest and smallest values are at the ends
    sorted_A = sorted(A)
    n = len(sorted_A)

    # option 1: the three biggest values
    biggest_three = sorted_A[n - 1] * sorted_A[n - 2] * sorted_A[n - 3]

    # option 2: the two smallest values times the biggest (two negatives make a positive)
    two_smallest_and_biggest = sorted_A[0] * sorted_A[1] * sorted_A[n - 1]

    # the answer is whichever option is larger
    return max(biggest_three, two_smallest_and_biggest)


# test cases (first one is the Codility example)
print(solution([-3, 1, 2, -2, 5, 6]))
print(solution([-10, -10, 1, 3, 2]))
print(solution([-5, -4, -3, -2]))
print(solution([1, 2, 3]))
