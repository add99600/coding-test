# 문제 설명
# 정수 n과 길이 3인 리스트 slicer, 그리고 정수 리스트 num_list가 주어집니다.
# slicer의 원소를 차례대로 a, b, c라고 할 때,
# n의 값에 따라 num_list를 다음과 같이 슬라이싱합니다.
#
# n = 1 :
#   num_list의 0번 인덱스부터 b번 인덱스까지 (b 포함)
#
# n = 2 :
#   num_list의 a번 인덱스부터 마지막 인덱스까지
#
# n = 3 :
#   num_list의 a번 인덱스부터 b번 인덱스까지 (b 포함)
#
# n = 4 :
#   num_list의 a번 인덱스부터 b번 인덱스까지 (b 포함)
#   c 간격으로 슬라이싱
#
# 올바르게 슬라이싱한 리스트를 return 하도록
# solution 함수를 작성하세요.
#
# 제한사항
# - n은 1, 2, 3, 4 중 하나입니다.
# - slicer의 길이 = 3
# - 0 ≤ a ≤ b ≤ num_list의 길이 - 1
# - 1 ≤ c ≤ 3
# - 5 ≤ num_list의 길이 ≤ 30
# - 0 ≤ num_list의 원소 ≤ 100
#
# 입출력 예
# n = 3
# slicer = [1, 5, 2]
# num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# result = [2, 3, 4, 5, 6]
#
# n = 4
# slicer = [1, 5, 2]
# num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# result = [2, 4, 6]
#
# 입출력 예 설명
#
# 예제 1
# 1번 인덱스부터 5번 인덱스까지 자르면
# [2, 3, 4, 5, 6] 입니다.
#
# 예제 2
# 1번 인덱스부터 5번 인덱스까지를
# 2 간격으로 자르면
# [2, 4, 6] 입니다.

def solution(n, slicer, num_list):
    answer = []
    a = slicer[0]
    b = slicer[1]
    c = slicer[2]
    if n == 1:
        answer = num_list[0:b+1]
    elif n == 2:
        answer = num_list[a:]
    elif n == 3:
        answer = num_list[a:b+1]
    elif n == 4:
        answer = num_list[a:b+1:c]

    return answer