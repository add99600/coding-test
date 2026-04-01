# 문자열 phone_number가 주어진다.

# 전화번호의 뒷 4자리를 제외한
# 나머지 모든 숫자를 '*'로 가린 문자열을 만들어
# return하도록 solution 함수를 완성한다.

# 제한 조건
# phone_number의 길이는 4 이상 20 이하이다.

# 입출력 예
# phone_number     return
# "01033334444"     "*******4444"
# "027778888"       "*****8888"

# 예시 설명
# 뒤의 4자리를 제외한 앞부분을 모두 '*'로 바꾼다.

def solution(phone_number):
    answer = []
    phone_number = list(phone_number)
    noMasking_index = len(phone_number) - 4
    for i in range(noMasking_index):
        answer += '*'
    answer += phone_number[noMasking_index:]
  
    return ''.join(answer)