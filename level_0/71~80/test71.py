# 문제 설명
# 정수 리스트 num_list와 정수 n이 주어질 때,
# n번째 원소부터 마지막 원소까지의
# 모든 원소를 담은 리스트를 return 하도록
# solution 함수를 작성하세요.
#
# ※ 여기서 n번째 원소는
#   사람이 세는 순서(1번부터 시작)를 의미합니다.
#
# 제한사항
# - 2 ≤ num_list의 길이 ≤ 30
# - 1 ≤ num_list의 원소 ≤ 9
# - 1 ≤ n ≤ num_list의 길이
#
# 입출력 예
# num_list = [2, 1, 6], n = 3
# result = [6]
#
# num_list = [5, 2, 1, 7, 5], n = 2
# result = [2, 1, 7, 5]
#
# 입출력 예 설명
#
# 예제 1
# 세 번째 원소부터 끝까지는
# [6] 이므로 이를 반환합니다.
#
# 예제 2
# 두 번째 원소부터 끝까지는
# [2, 1, 7, 5] 이므로 이를 반환합니다.

def solution(num_list, n):
    answer = num_list[n-1:]
    return answer