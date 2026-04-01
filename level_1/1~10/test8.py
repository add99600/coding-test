# 양의 정수 x가 하샤드 수인지 판별하는 문제이다.

# 하샤드 수란,
# x의 자릿수의 합으로 x가 나누어 떨어지는 수를 의미한다.

# 예를 들어,
# 18의 자릿수 합은 1 + 8 = 9이고
# 18은 9로 나누어 떨어지므로 하샤드 수이다.

# 자연수 x를 입력받아
# x가 하샤드 수이면 true,
# 아니면 false를 return하도록 solution 함수를 완성한다.

# 제한 조건
# x는 1 이상 10000 이하의 정수이다.

# 입출력 예
# x    return
# 10   true
# 12   true
# 11   false
# 13   false

# 예시 설명
# 10 → 자릿수 합 1 → 10 % 1 == 0 → true
# 12 → 자릿수 합 3 → 12 % 3 == 0 → true
# 11 → 자릿수 합 2 → 11 % 2 != 0 → false
# 13 → 자릿수 합 4 → 13 % 4 != 0 → false

def solution(x):
    answer = True
    sum = 0

    x_list = list(str(x))

    for i in range(len(x_list)):
        sum += int(x_list[i])
    
    if x % sum == 0:
        return True
    else:
        return False

    return answer