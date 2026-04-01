# 문제 설명
# 문자열 my_string과 이차원 정수 배열 queries가 매개변수로 주어집니다.
#
# queries의 각 원소는 [s, e] 형태이며,
# 이는 my_string의 인덱스 s부터 인덱스 e까지의 부분 문자열을
# 뒤집으라는 의미입니다.
#
# queries에 들어있는 명령을 순서대로 모두 처리한 뒤의
# 최종 문자열을 return 하는 solution 함수를 작성해 주세요.
#
# 제한사항
# my_string은 영소문자로만 이루어져 있습니다.
# 1 ≤ my_string의 길이 ≤ 1,000
# 1 ≤ queries의 길이 ≤ 1,000
# 각 query는 [s, e] 형태이며
# 0 ≤ s ≤ e < my_string의 길이 를 만족합니다.
#
# 입출력 예
# my_string = "rermgorpsam"
# queries = [[2, 3], [0, 7], [5, 9], [6, 10]]
# result = "programmers"
#
# 입출력 예 설명
# 초기값: "rermgorpsam"
#
# [2, 3]  → 인덱스 2~3 뒤집기 → "remrgorpsam"
# [0, 7]  → 인덱스 0~7 뒤집기 → "progrmersam"
# [5, 9]  → 인덱스 5~9 뒤집기 → "prograsremm"
# [6, 10] → 인덱스 6~10 뒤집기 → "programmers"
#
# 따라서 최종 결과는 "programmers" 입니다.
def solution(my_string, queries):
    answer = ''
    return answer