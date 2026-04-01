# 문제 설명
# 어떤 문자열에서 접두사는 처음부터 특정 인덱스까지의 문자열을 의미합니다.
# 예를 들어 "banana"의 접두사는
# "b", "ba", "ban", "bana", "banan", "banana" 입니다.
#
# 문자열 my_string과 문자열 is_prefix가 주어질 때,
# is_prefix가 my_string의 접두사이면 1을,
# 아니면 0을 return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - 1 ≤ my_string의 길이 ≤ 100
# - 1 ≤ is_prefix의 길이 ≤ 100
# - 두 문자열은 모두 영소문자로만 이루어져 있습니다.
#
# 입출력 예
# my_string = "banana", is_prefix = "ban" → 1
# my_string = "banana", is_prefix = "nan" → 0
# my_string = "banana", is_prefix = "abcd" → 0
# my_string = "banana", is_prefix = "bananan" → 0
#
# 입출력 예 설명
#
# 예제 1
# "ban"은 "banana"의 접두사이므로 1을 반환합니다.
#
# 예제 2
# "nan"은 처음부터 시작하지 않으므로 접두사가 아니어서 0을 반환합니다.
#
# 예제 3
# "abcd"는 "banana"의 접두사가 아니므로 0을 반환합니다.
#
# 예제 4
# "bananan"은 길이가 더 길기 때문에 접두사가 아니므로 0을 반환합니다.
def solution(my_string, is_prefix):
    answer = 0
    if len(my_string) < len(is_prefix):
        answer = 0
    elif my_string .startswith(is_prefix):
        answer = 1
    else:
        answer = 0
    return answer