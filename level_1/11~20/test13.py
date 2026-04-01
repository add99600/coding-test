# 대문자와 소문자가 섞여있는 문자열 s가 주어진다.

# 문자열 s에서 'p'의 개수와 'y'의 개수를 비교한다.
# (대문자와 소문자는 구별하지 않는다.)

# 'p'의 개수와 'y'의 개수가 같으면 True를 return하고,
# 다르면 False를 return하도록 solution 함수를 완성한다.

# 'p'와 'y'가 모두 하나도 없는 경우에는
# 항상 True를 return한다.

# 제한사항
# 문자열 s의 길이는 50 이하의 자연수이다.
# 문자열 s는 알파벳으로만 이루어져 있다.

# 입출력 예
# s           answer
# "pPoooyY"   True
# "Pyy"       False

# 예시 설명
# "pPoooyY" → 'p' 2개, 'y' 2개 → True
# "Pyy" → 'p' 1개, 'y' 2개 → False

def solution(s):
    p_count = 0
    y_count = 0

    for i in list(s):
        if i == 'p' or i == "P":
            p_count += 1
        elif i == 'y' or i == 'Y':
            y_count += 1

    if p_count == y_count:
        return True
    else:
        return False