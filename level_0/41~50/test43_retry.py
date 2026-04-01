# 문제 설명
# 정수 l과 r이 주어졌을 때,
# l 이상 r 이하의 정수 중에서 숫자 "0"과 "5"로만 이루어진
# 모든 정수를 오름차순으로 저장한 배열을 return 하는
# solution 함수를 완성해 주세요.
#
# 만약 그러한 정수가 없다면,
# -1이 담긴 배열을 return 합니다.
#
# 제한사항
# 1 ≤ l ≤ r ≤ 1,000,000
#
# 입출력 예
# l = 5, r = 555
# result = [5, 50, 55, 500, 505, 550, 555]
#
# l = 10, r = 20
# result = [-1]
#
# 입출력 예 설명
# 5 이상 555 이하의 0과 5로만 이루어진 정수는
# 5, 50, 55, 500, 505, 550, 555 입니다.
#
# 10 이상 20 이하에서는
# 0과 5로만 이루어진 정수가 없으므로 [-1]을 return 합니다.


def solution(l, r):
    answer = []
    for i in range(l, r+1):
        isValid = True
        for j in str(i):
            if j != "0" and j != "5":
                isValid = False
                break

        if isValid == True:
            answer.append(i)

    if answer:
        return answer  # 오타 수정!
    else:
        return [-1]  # return 추가, 리스트로!