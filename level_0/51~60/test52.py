# 문제 설명
# 길이가 같은 문자열 배열 my_strings와
# 이차원 정수 배열 parts가 매개변수로 주어집니다.
#
# parts[i]는 [s, e] 형태이며,
# 이는 my_strings[i]에서 인덱스 s부터 e까지의
# 부분 문자열을 의미합니다.
#
# 각 my_strings[i]의 parts[i]에 해당하는 부분 문자열을  
# 순서대로 이어 붙인 문자열을 return 하는
# solution 함수를 작성해 주세요.
#
# 제한사항
# 1 ≤ my_strings의 길이 = parts의 길이 ≤ 100
# 1 ≤ my_strings의 각 원소 길이 ≤ 100
# parts[i] = [s, e]일 때
# 0 ≤ s ≤ e < my_strings[i]의 길이
#
# 입출력 예
# my_strings = ["progressive", "hamburger", "hammer", "ahocorasick"]
# parts = [[0, 4], [1, 2], [3, 5], [7, 7]]
# result = "programmers"
#
# 입출력 예 설명
# i | my_strings[i] | parts[i] | 부분 문자열
# 0 | "progressive" | [0, 4]   | "progr"
# 1 | "hamburger"   | [1, 2]   | "am"
# 2 | "hammer"      | [3, 5]   | "mer"
# 3 | "ahocorasick" | [7, 7]   | "s"
#
# 위 부분 문자열들을 순서대로 이어 붙이면
# "programmers"가 됩니다.

def solution(my_strings, parts):
    answer = ''
    for i in range(len(my_strings)):
        strings = my_strings[i]
        layout = parts[i]
        answer += strings[layout[0]:layout[1]+1]
    return answer