# 절댓값을 담은 정수 배열 absolutes와
# 각 정수의 부호를 나타내는 불리언 배열 signs가 주어진다.

# signs[i]가 True이면
# absolutes[i]는 양수이고,

# signs[i]가 False이면
# absolutes[i]는 음수이다.

# 실제 정수들의 값을 계산한 뒤,
# 그 합을 return하도록 solution 함수를 완성한다.

# 제한사항
# absolutes의 길이는 1 이상 1,000 이하이다.
# absolutes의 각 원소는 1 이상 1,000 이하이다.
# signs의 길이는 absolutes의 길이와 같다.
# signs[i]가 True이면 양수, False이면 음수를 의미한다.

# 입출력 예
# absolutes      signs                    result
# [4, 7, 12]     [True, False, True]      9
# [1, 2, 3]      [False, False, True]     0

# 예시 설명
# 예제 1
# 실제 값은 4, -7, 12 이므로
# 합은 9이다.

# 예제 2
# 실제 값은 -1, -2, 3 이므로
# 합은 0이다.

def solution(absolutes, signs):
    answer = 0
    for i in range(len(signs)):
        if (signs[i]):
            answer += absolutes[i]
        else:
            minor = absolutes[i] * -1
            answer += minor
    return answer