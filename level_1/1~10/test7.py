# 정수 n이 매개변수로 주어진다.

# n의 각 자릿수를 분리한 뒤,
# 큰 것부터 작은 순으로 정렬하여
# 새로운 정수를 만들어 return하도록
# solution 함수를 완성한다.

# 예를 들어,
# n이 118372이면
# 자릿수를 내림차순으로 정렬한 873211을 return한다.

# 제한 조건
# n은 1 이상 8,000,000,000 이하인 자연수이다.

# 입출력 예
# n        return
# 118372   873211

def solution(n):
    n = str(n)
    n = list(n)
    n = sorted(n, reverse=True)
    n = ''.join(n)
    n = int(n)
    return n