# 문제 설명
# 어떤 문자열에서 접미사는 특정 인덱스부터 끝까지의 문자열을 의미합니다.
# 예를 들어 "banana"의 접미사는
# "banana", "anana", "nana", "ana", "na", "a" 입니다.
#
# 문자열 my_string이 주어질 때,
# my_string의 모든 접미사를 구한 뒤
# 이를 사전순으로 정렬한 문자열 배열을 return 하는
# solution 함수를 작성하세요.
#
# 제한사항
# - my_string은 알파벳 소문자로만 이루어져 있습니다.
# - 1 ≤ my_string의 길이 ≤ 100
#
# 입출력 예
# my_string = "banana"
# result = ["a", "ana", "anana", "banana", "na", "nana"]
#
# my_string = "programmers"
# result = [
#   "ammers", "ers", "grammers", "mers", "mmers",
#   "ogrammers", "programmers", "rammers",
#   "rogrammers", "rs", "s"
# ]
#
# 입출력 예 설명
#
# 예제 1
# "banana"의 모든 접미사는
# "banana", "anana", "nana", "ana", "na", "a"
# 이며 이를 사전순으로 정렬하면
# ["a", "ana", "anana", "banana", "na", "nana"] 입니다.
#
# 예제 2
# "programmers"의 모든 접미사는
# "programmers", "rogrammers", "ogrammers", "grammers",
# "rammers", "ammers", "mmers", "mers",
# "ers", "rs", "s"
# 이며 이를 사전순으로 정렬하면
# ["ammers", "ers", "grammers", "mers", "mmers",
#  "ogrammers", "programmers", "rammers",
#  "rogrammers", "rs", "s"] 입니다.
def solution(my_string):
    answer = []
    length = len(my_string)
    for i in range(len(list(my_string))):
        answer.append(my_string[i:])
    answer.sort()
    return answer