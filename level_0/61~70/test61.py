# 문제 설명
# 알파벳 대소문자로만 이루어진 문자열 my_string이 주어질 때,
# 다음 순서대로 각 알파벳의 개수를 담은 길이 52의 정수 배열을
# return 하는 solution 함수를 작성하세요.
#
# 순서:
# 'A' ~ 'Z' (대문자 26개)
# 'a' ~ 'z' (소문자 26개)
#
# 즉,
# my_string에서 'A'의 개수,
# 'B'의 개수,
# ...
# 'Z'의 개수,
# 'a'의 개수,
# 'b'의 개수,
# ...
# 'z'의 개수를 차례대로 저장합니다.
#
# 제한사항
# - 1 ≤ my_string의 길이 ≤ 1,000
#
# 입출력 예
# my_string = "Programmers"
#
# result =
# [
#  0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
#  1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0
# ]
#
# 입출력 예 설명
#
# "Programmers"에서
# 'P' 1개
# 'a' 1개
# 'e' 1개
# 'g' 1개
# 'm' 2개
# 'o' 1개
# 'r' 3개
# 's' 1개
# 이므로 해당 위치에 맞게 개수를 저장한
# 길이 52의 배열을 반환합니다.

def solution(my_string):
    answer = [0] * 52
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

    for char in my_string:
        if char in alphabet:
            index = alphabet.index(char)
            answer[index] += 1
    return answer