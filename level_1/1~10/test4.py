# 자연수 n이 매개변수로 주어진다.

# n을 어떤 자연수 x로 나누었을 때
# 나머지가 1이 되도록 하는
# 가장 작은 자연수 x를 찾아 return하도록
# solution 함수를 완성한다.

# 답이 항상 존재함은 증명될 수 있다.

# 제한사항
# 3 ≤ n ≤ 1,000,000

# 입출력 예
# n    result
# 10   3
# 12   11

# 예시 설명
# 10을 3으로 나누면 나머지가 1이다.
# 3보다 작은 자연수 중에서는 조건을 만족하는 수가 없으므로
# 3을 return한다.

# 12를 11로 나누면 나머지가 1이다.
# 11보다 작은 자연수 중에서는 조건을 만족하는 수가 없으므로
# 11을 return한다.
def solution(n):
    answer = 0
    for i in range(1,n):
        if n%i == 1:
            answer += i
            return answer
    return answer