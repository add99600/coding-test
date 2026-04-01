# 문제 설명
# 문자열 my_string과 정수 배열 index_list가 매개변수로 주어집니다.
#
# my_string에서 index_list에 들어있는 각 인덱스에 해당하는
# 글자들을 순서대로 이어 붙인 문자열을 return 하는
# solution 함수를 작성해 주세요.
#
# 제한사항
# 1 ≤ my_string의 길이 ≤ 1,000
# my_string은 영소문자로만 이루어져 있습니다.
# 1 ≤ index_list의 길이 ≤ 1,000
# 0 ≤ index_list의 원소 < my_string의 길이
#
# 입출력 예
# my_string = "cvsgiorszzzmrpaqpe"
# index_list = [16, 6, 5, 3, 12, 14, 11, 11, 17, 12, 7]
# result = "programmers"
#
# my_string = "zpiaz"
# index_list = [1, 2, 0, 0, 3]
# result = "pizza"
#
# 입출력 예 설명
# index_list에 있는 값은 my_string의 인덱스를 의미합니다.
# 해당 인덱스의 문자들을 index_list의 순서대로 이어 붙이면 됩니다.
#
# 예제 1에서는 각 인덱스에 해당하는 문자를 순서대로 이어 붙이면
# "programmers"가 됩니다.
#
# 예제 2에서는 각 인덱스에 해당하는 문자를 순서대로 이어 붙이면
# "pizza"가 됩니다.

def solution(my_string, index_list):
    answer = ''
    return answer