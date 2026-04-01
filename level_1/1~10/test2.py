# 정수를 담고 있는 배열 arr가 주어진다.

# arr의 모든 원소의 평균값을 계산하여
# return하는 solution 함수를 완성한다.

# 제한사항
# arr의 길이는 1 이상 100 이하이다.
# arr의 원소는 -10,000 이상 10,000 이하인 정수이다.

# 입출력 예
# arr            return
# [1, 2, 3, 4]   2.5
# [5, 5]         5

# 예시 설명
# [1, 2, 3, 4]의 평균은 (1+2+3+4) / 4 = 2.5 이다.
# [5, 5]의 평균은 (5+5) / 2 = 5 이다.
def solution(arr):
    answer = 0
    length = len(arr)
    for i in arr:
        answer += i
    answer = answer/length
    return answer