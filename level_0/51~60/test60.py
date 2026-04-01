# 문제 설명
# 두 정수 q, r과 문자열 code가 주어질 때,
# code의 각 인덱스를 q로 나누었을 때 나머지가 r인 위치의 문자를
# 앞에서부터 순서대로 이어 붙인 문자열을 return 하는
# solution 함수를 작성하세요.
#
# 제한사항
# - 0 ≤ r < q ≤ 20
# - r < code의 길이 ≤ 1,000
# - code는 영소문자로만 이루어져 있습니다.
#
# 입출력 예
# q = 3, r = 1, code = "qjnwezgrpirldywt"
# result = "jerry"
#
# q = 1, r = 0, code = "programmers"
# result = "programmers"
#
# 입출력 예 설명
#
# 예제 1
# 각 인덱스를 q(3)로 나눈 나머지를 계산했을 때
# 나머지가 1인 인덱스의 문자들을 순서대로 이어 붙이면
# "jerry"가 됩니다.
#
# 예제 2
# q가 1이므로 모든 인덱스를 1로 나눈 나머지는 0입니다.
# 따라서 모든 문자를 순서대로 이어 붙이면
# "programmers"가 됩니다.

def solution(q, r, code):
    answer = ''

    for i in range(len(code)):
        if i%q == r:
            answer += code[i]

    return answer