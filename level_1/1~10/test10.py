# 자연수 n이 주어진다.

# n의 각 자릿수를 뒤집어서
# 각 자리 숫자를 원소로 가지는 배열을 만들어
# return하도록 solution 함수를 완성한다.

# 예를 들어,
# n이 12345이면
# 각 자릿수를 뒤집은 배열 [5, 4, 3, 2, 1]을 return한다.

# 제한 조건
# n은 10,000,000,000 이하인 자연수이다.

# 입출력 예
# n      return
# 12345  [5, 4, 3, 2, 1]

def solution(n):
    answer = []
    n = str(n)
    n = n[::-1]
    for i in n:
        answer.append(int(i))
    return answer