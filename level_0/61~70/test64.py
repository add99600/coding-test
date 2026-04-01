# 문제 설명
# 정수 start_num와 end_num가 주어질 때,
# start_num에서 end_num까지
# 1씩 감소하는 수들을 차례대로 담은 리스트를
# return 하도록 solution 함수를 작성하세요.
#
# 제한사항
# - 0 ≤ end_num ≤ start_num ≤ 50
#
# 입출력 예
# start_num = 10
# end_num = 3
# result = [10, 9, 8, 7, 6, 5, 4, 3]
#
# 입출력 예 설명
#
# 10부터 시작하여 1씩 감소하면서
# 3까지 포함한 리스트는
# [10, 9, 8, 7, 6, 5, 4, 3] 입니다.

def solution(start_num, end_num):
    answer = []
    while start_num >= end_num:
        answer.append(start_num)
        start_num -= 1
        print(answer)

    return answer

solution(10, 3)
