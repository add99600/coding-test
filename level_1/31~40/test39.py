# 문자열 s와 정수 n이 주어진다.
# 시저 암호 방식으로 문자열을 변환해야 한다.

# 시저 암호 규칙
# 각 알파벳을 n만큼 뒤로 이동시킨다.

# 예시
# "AB" 를 1만큼 밀면 "BC"
# "AB" 를 3만큼 밀면 "DE"

# 알파벳은 끝까지 가면 다시 처음으로 돌아간다.
# 예: "z" 를 1만큼 밀면 "a"

# 공백은 이동시키지 않고 그대로 둔다.

# 문자열은 대문자, 소문자, 공백으로만 이루어져 있다.
# 대문자와 소문자는 각각 따로 처리해야 한다.

# 처리 과정
# 1. 문자열을 한 글자씩 확인한다.
# 2. 공백이면 그대로 결과에 추가한다.
# 3. 소문자라면 a~z 범위 안에서 n만큼 이동한다.
# 4. 대문자라면 A~Z 범위 안에서 n만큼 이동한다.

# 예시 입력
# s = "a B z"
# n = 4

# 처리 결과
# "e F d"

# 위 규칙에 맞게 문자열을 변환하여
# 결과 문자열을 return 하도록 solution 함수를 완성한다.

def solution(s, n):
    answer = ''
    lower = list("abcdefghijklmnopqrstuvwxyz")
    upper = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    for i in s:
        if i == ' ':
            answer += ' '
        elif i.islower():
            lower_index = lower.index(i)
            answer += lower[(lower_index + n) % 26]
        elif i.isupper():
            upper_index = upper.index(i)
            answer += upper[(upper_index + n) % 26]

    return answer