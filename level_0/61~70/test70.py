# 문제 설명
# 정수 배열 arr와 query가 주어집니다.
#
# query를 처음부터 끝까지 순회하면서
# 다음 작업을 반복합니다.
#
# i가 짝수 인덱스일 때 (0, 2, 4, ...)
#   arr에서 query[i]번 인덱스를 제외하고
#   query[i]번 인덱스 "뒤쪽 부분"을 잘라서 버립니다.
#   → 즉, 0번부터 query[i]번 인덱스까지 남깁니다.
#
# i가 홀수 인덱스일 때 (1, 3, 5, ...)
#   arr에서 query[i]번 인덱스를 제외하고
#   query[i]번 인덱스 "앞쪽 부분"을 잘라서 버립니다.
#   → 즉, query[i]번 인덱스부터 끝까지 남깁니다.
#
# 모든 query 처리가 끝난 후
# 남은 arr의 부분 배열을 return 하도록
# solution 함수를 작성하세요.
#
# 제한사항
# - 5 ≤ arr의 길이 ≤ 100,000
# - 0 ≤ arr의 원소 ≤ 100
# - 1 ≤ query의 길이 < min(50, arr의 길이 / 2)
# - query의 각 원소는
#   현재 남아있는 arr의 길이보다 작습니다.
#
# 입출력 예
# arr = [0, 1, 2, 3, 4, 5]
# query = [4, 1, 2]
# result = [1, 2, 3]
#
# 입출력 예 설명
#
# 1) i = 0 (짝수)
#    query[0] = 4
#    [0, 1, 2, 3, 4, 5] → [0, 1, 2, 3, 4]
#
# 2) i = 1 (홀수)
#    query[1] = 1
#    [0, 1, 2, 3, 4] → [1, 2, 3, 4]
#
# 3) i = 2 (짝수)
#    query[2] = 2
#    [1, 2, 3, 4] → [1, 2, 3]
#
# 최종 결과는 [1, 2, 3] 입니다.

def solution(arr, query):
    answer = arr
    for i in range(len(query)):
        if i % 2 == 0:
            answer = answer[:query[i]+1]
        elif i % 2 == 1:
            answer = answer[query[i]:]
    return answer
