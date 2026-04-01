# 자연수 N이 주어진다.

# N의 각 자릿수를 모두 더한 값을 계산하여
# return하도록 solution 함수를 완성한다.

# 예를 들어,
# N이 123이면
# 1 + 2 + 3 = 6을 return한다.

# 제한사항
# N은 100,000,000 이하의 자연수이다.

# 입출력 예
# N     answer
# 123   6
# 987   24

# 예시 설명
# 123 → 1 + 2 + 3 = 6
# 987 → 9 + 8 + 7 = 24

def solution(n):
    answer = 0

    n = str(n)
    n = list(n)

    for i in n:
        answer += int(i)

    return answer