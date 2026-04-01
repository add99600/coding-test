# 문제 설명
# 문자열 my_string과 정수 k가 주어질 때,
# my_string을 k번 반복한 문자열을 return 하는
# solution 함수를 작성해 주세요.
#
# 제한사항
# 1 ≤ my_string의 길이 ≤ 100
# my_string은 영소문자로만 이루어져 있습니다.
# 1 ≤ k ≤ 100
#
# 입출력 예
# "string"   3   -> "stringstringstring"
# "love"    10   -> "lovelovelovelovelovelovelovelovelovelove"
#
# 입출력 예 설명
# #1 "string"을 3번 반복 -> "stringstringstring"
# #2 "love"를 10번 반복 -> "lovelovelovelovelovelovelovelovelovelove"

def solution(my_string, k):
    answer = ''
    for i in range(k):
        answer += my_string
    return answer