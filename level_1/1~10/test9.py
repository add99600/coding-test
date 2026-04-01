# 양의 정수 n이 주어진다.

# n이 어떤 양의 정수 x의 제곱인지 판별한다.

# n이 양의 정수 x의 제곱이라면
# (x + 1)의 제곱을 return한다.

# n이 양의 정수 x의 제곱이 아니라면
# -1을 return하도록 solution 함수를 완성한다.

# 제한 사항
# n은 1 이상 50,000,000,000,000 이하인 양의 정수이다.

# 입출력 예
# n     return
# 121   144
# 3     -1

# 예시 설명
# 121은 11의 제곱이다.
# 따라서 (11 + 1)의 제곱인 144를 return한다.

# 3은 어떤 양의 정수의 제곱도 아니므로
# -1을 return한다.

def solution(n):
    for i in range(1, n+1):
        if n == i**2:
            answer = (i + 1)**2
            return answer
    return -1