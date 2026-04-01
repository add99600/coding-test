# 두 정수 a, b가 주어진다.

# a와 b 사이에 속한 모든 정수의 합을 구하여
# return하도록 solution 함수를 완성한다.

# 예를 들어,
# a = 3, b = 5이면
# 3 + 4 + 5 = 12를 return한다.

# 제한 조건
# a와 b가 같은 경우에는 그 값을 그대로 return한다.
# a와 b는 -10,000,000 이상 10,000,000 이하의 정수이다.
# a와 b의 대소관계는 정해져 있지 않다.

# 입출력 예
# a   b   return
# 3   5   12
# 3   3   3
# 5   3   12

# 예시 설명
# 3과 5 사이의 정수는 3, 4, 5이므로 합은 12이다.
# 3과 3은 같으므로 3을 return한다.
# 5와 3 사이의 정수는 3, 4, 5이므로 합은 12이다.

def solution(a, b):
    answer = 0
    start_num = a
    end_num = b

    if a > b:
        start_num = b
        end_num = a
    
    for i in range(start_num, end_num+1):
        answer += i

    return answer