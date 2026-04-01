# 문자열 배열 seoul이 주어진다.

# seoul의 원소 중 "Kim"의 위치 x를 찾는다.
# (인덱스는 0부터 시작한다.)

# "김서방은 x에 있다"라는 문자열을 만들어
# return하도록 solution 함수를 완성한다.

# 제한 사항
# seoul의 길이는 1 이상 1000 이하이다.
# seoul의 각 원소는 길이 1 이상 20 이하인 문자열이다.
# "Kim"은 seoul에 반드시 한 번만 포함되어 있다.
# 잘못된 값이 입력되는 경우는 없다.

# 입출력 예
# seoul             return
# ["Jane", "Kim"]   "김서방은 1에 있다"

# 예시 설명
# "Kim"의 인덱스는 1이므로
# "김서방은 1에 있다"를 return한다.

def solution(seoul):
    answer = ''
    for i in range(len(seoul)):
        if seoul[i] == "Kim":
            answer = '김서방은 ' + str(i) + '에 있다'
            return answer