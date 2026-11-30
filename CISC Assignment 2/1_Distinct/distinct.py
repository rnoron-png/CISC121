# Distinct - count how many different values are in A

def solution(A):
    # an empty list has no values
    if len(A) == 0:
        return 0

    # sort so equal values end up next to each other
    sorted_A = sorted(A)

    # the first value always counts, then add 1 each time a value differs from the one before it
    count = 1
    for i in range(1, len(sorted_A)):
        if sorted_A[i] != sorted_A[i - 1]:
            count = count + 1

    return count


# test cases (first one is the Codility example)
print(solution([2, 1, 1, 2, 3, 1]))
print(solution([]))
print(solution([7, 7, 7]))
print(solution([-1, 0, 1]))
