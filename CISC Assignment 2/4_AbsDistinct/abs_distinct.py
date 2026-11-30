# AbsDistinct - count how many different absolute values are in A

def solution(A):
    # make a new list with the absolute value of each number (-3 becomes 3)
    abs_values = []
    for value in A:
        abs_values.append(abs(value))

    # sort so equal values end up next to each other
    abs_values.sort()

    # the first value always counts, then add 1 each time a value differs from the one before it
    count = 1
    for i in range(1, len(abs_values)):
        if abs_values[i] != abs_values[i - 1]:
            count = count + 1

    return count


# test cases (first one is the Codility example)
print(solution([-5, -3, -1, 0, 3, 6]))
print(solution([-1, 1]))
print(solution([0]))
print(solution([-4, -2, 0, 2, 4]))
