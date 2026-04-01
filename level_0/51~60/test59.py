# 문제 설명
# 문자열 my_string과 두 정수 m, c가 주어집니다.
# my_string을 한 줄에 m글자씩 가로로 적었을 때,
# 왼쪽부터 세로로 c번째 열에 적힌 글자들을
# 하나의 문자열로 만들어 return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - my_string은 영소문자로만 이루어져 있습니다.
# - 1 ≤ m ≤ my_string의 길이 ≤ 1,000
# - m은 my_string 길이의 약수입니다.
# - 1 ≤ c ≤ m
#
# 입출력 예
# my_string = "ihrhbakrfpndopljhygc", m = 4, c = 2
# result = "happy"
#
# my_string = "programmers", m = 1, c = 1
# result = "programmers"
#
# 입출력 예 설명
#
# 예제 1
# 문자열을 한 줄에 4글자씩 가로로 쓰면 다음과 같습니다.
#
# 1열  2열  3열  4열
#  i    h    r    h
#  b    a    k    r
#  f    p    n    d
#  o    p    l    j
#  h    y    g    c
#
# 여기서 2열에 적힌 글자를 위에서 아래로 읽으면
# "happy"가 되므로 이를 반환합니다.
#
# 예제 2
# m이 1이므로 한 줄에 1글자씩 쓰는 것과 같습니다.
# 따라서 1열을 세로로 읽으면 "programmers"가 됩니다.
# 이를 그대로 반환합니다.

def solution(my_string, m, c):
    answer = ''
    matrix = []
    x_row = []
    x_count = 0
    my_string = list(my_string)

    for i in range(len(my_string)):
        x_count += 1 
        x_row.append(my_string[i])

        if x_count == m:
            matrix.append(x_row)
            x_row = []
            x_count = 0

    for j in range(len(matrix)):
        answer += matrix[j][c-1]

    return answer

solution("ihrhbakrfpndopljhygc", 4, 2)