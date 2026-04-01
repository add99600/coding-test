# 문제 설명
# 정수 n과 k가 주어졌을 때,
# 1 이상 n 이하의 정수 중에서
# k의 배수를 오름차순으로 저장한 배열을
# return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - 1 ≤ n ≤ 1,000,000
# - 1 ≤ k ≤ min(1,000, n)
#
# 입출력 예
# n = 10, k = 3
# result = [3, 6, 9]
#
# n = 15, k = 5
# result = [5, 10, 15]
#
# 입출력 예 설명
#
# 예제 1
# 1 이상 10 이하의 정수 중
# 3의 배수는 3, 6, 9 이므로
# [3, 6, 9]를 반환합니다.
#
# 예제 2
# 1 이상 15 이하의 정수 중
# 5의 배수는 5, 10, 15 이므로
# [5, 10, 15]를 반환합니다.

def solution(n, k):
    answer = []

    for i in range(1, n+1):
        number = k*i
        if number > n:
            break;
        else:
            answer.append(number)

    return answer