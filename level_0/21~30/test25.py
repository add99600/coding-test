def solution(a, b):
    answer1 = (str(a) + str(b))
    answer2 = (2*a*b)
    answer1 = int(answer1)
    answer2 = int(answer2)

    if answer1 > answer2:
        return answer1
    else:
        return answer2

result = solution(10, 61)
print(result)