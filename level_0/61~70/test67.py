# 문제 설명
# 정수 리스트 num_list가 주어질 때,
# 처음으로 등장하는 음수의 인덱스를 return 하도록
# solution 함수를 작성하세요.
#
# 만약 음수가 없다면 -1을 반환합니다.
#
# 제한사항
# - 5 ≤ num_list의 길이 ≤ 100
# - -10 ≤ num_list의 원소 ≤ 100
#
# 입출력 예
# num_list = [12, 4, 15, 46, 38, -2, 15]
# result = 5
#
# num_list = [13, 22, 53, 24, 15, 6]
# result = -1
#
# 입출력 예 설명
#
# 예제 1
# 5번 인덱스에서 처음으로 음수(-2)가 등장하므로
# 5를 반환합니다.
#
# 예제 2
# 리스트에 음수가 존재하지 않으므로
# -1을 반환합니다.
def solution(num_list):
    for i in range(len(num_list)):
        if num_list[i] < 0:
            return i
    return -1