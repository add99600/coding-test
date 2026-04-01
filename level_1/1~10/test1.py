# 정수 num이 주어진다.

# num이 짝수이면 "Even"을 반환하고,
# num이 홀수이면 "Odd"를 반환하도록
# solution 함수를 완성한다.

# 제한 조건
# num은 int 범위의 정수이다.
# 0은 짝수이다.

# 입출력 예
# num    return
# 3      "Odd"
# 4      "Even"

# 예시 설명
# 3은 홀수이므로 "Odd"를 반환한다.
# 4는 짝수이므로 "Even"을 반환한다.
def solution(num):
    if num%2 == 0:
        return "Even"
    else:
        return "Odd"