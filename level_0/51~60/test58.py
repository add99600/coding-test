# 문제 설명
# 문자열 my_string과 정수 s, e가 매개변수로 주어질 때,
# my_string에서 인덱스 s부터 인덱스 e까지의 부분 문자열을
# 뒤집은 결과를 return 하는 solution 함수를 작성하세요.
#
# 제한사항
# - my_string은 숫자와 알파벳으로만 이루어져 있습니다.
# - 1 ≤ my_string의 길이 ≤ 1,000
# - 0 ≤ s ≤ e < my_string의 길이
#
# 입출력 예
# my_string = "Progra21Sremm3", s = 6, e = 12
# result = "ProgrammerS123"
#
# my_string = "Stanley1yelnatS", s = 4, e = 10
# result = "Stanley1yelnatS"
#
# 입출력 예 설명
#
# 예제 1
# "Progra21Sremm3"에서
# 인덱스 6부터 12까지의 부분 문자열을 뒤집으면
# 전체 문자열이 "ProgrammerS123"이 됩니다.
#
# 예제 2
# "Stanley1yelnatS"에서
# 인덱스 4부터 10까지를 뒤집으면
# 원래 문자열과 동일하므로 그대로 반환합니다.

def solution(my_string, s, e):
    answer = ''
    return answer