# 문제 설명
# 어떤 문자열에서 접미사는 특정 인덱스부터 끝까지의 문자열을 의미합니다.
# 예를 들어 "banana"의 접미사는
# "banana", "anana", "nana", "ana", "na", "a" 입니다.
#
# 문자열 my_string과 문자열 is_suffix가 주어질 때,
# is_suffix가 my_string의 접미사이면 1을,
# 아니면 0을 return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - 1 ≤ my_string의 길이 ≤ 100
# - 1 ≤ is_suffix의 길이 ≤ 100
# - 두 문자열은 모두 영소문자로만 이루어져 있습니다.
#
# 입출력 예
# my_string = "banana", is_suffix = "ana" → 1
# my_string = "banana", is_suffix = "nan" → 0
# my_string = "banana", is_suffix = "wxyz" → 0
# my_string = "banana", is_suffix = "abanana" → 0
#
# 입출력 예 설명
#
# 예제 1
# "ana"는 "banana"의 접미사이므로 1을 반환합니다.
#
# 예제 2
# "nan"은 "banana"의 접미사가 아니므로 0을 반환합니다.
#
# 예제 3
# "wxyz"는 "banana"의 접미사가 아니므로 0을 반환합니다.
#
# 예제 4
# "abanana"는 길이가 더 길기 때문에 접미사가 아니므로 0을 반환합니다.

def solution(my_string, is_suffix):
    answer = 0
    if my_string.endswith(is_suffix):
        answer +=1

    return answer