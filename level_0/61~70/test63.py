# 문제 설명
# 문자열 my_string과 정수 배열 indices가 주어질 때,
# my_string에서 indices에 해당하는 인덱스의 글자를 제거한 뒤
# 남은 글자들을 순서대로 이어 붙인 문자열을
# return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - 1 ≤ indices의 길이 < my_string의 길이 ≤ 100
# - my_string은 영소문자로만 이루어져 있습니다.
# - 0 ≤ indices의 원소 < my_string의 길이
# - indices의 원소는 모두 서로 다릅니다.
#
# 입출력 예
# my_string = "apporoograpemmemprs"
# indices = [1, 16, 6, 15, 0, 10, 11, 3]
# result = "programmers"
#
# 입출력 예 설명
#
# 인덱스를 표로 나타내면 다음과 같습니다.
#
# index      0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18
# my_string  a  p  p  o  r  o  o  g  r  a   p  e  m  m  e  m  p  r  s
#
# indices에 포함된 인덱스의 문자들을 제거한 뒤
# 남은 문자들을 순서대로 이어 붙이면
# "programmers"가 됩니다.

def solution(my_string, indices):
    answer = ''
    for i in range(len(my_string)):
        if i not in indices:
            answer += my_string[i]

    return answer