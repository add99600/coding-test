# 정수 n이 주어진다.

# n의 모든 약수를 구한 뒤,
# 그 약수들을 모두 더한 값을 return하도록
# solution 함수를 완성한다.

# 제한 사항
# n은 0 이상 3000 이하인 정수이다.

# 입출력 예
# n    return
# 12   28
# 5    6

# 입출력 예 설명

# 예제 1
# 12의 약수는 1, 2, 3, 4, 6, 12이다.
# 이를 모두 더하면 28이다.

# 예제 2
# 5의 약수는 1, 5이다.
# 이를 모두 더하면 6이다.
def solution(n):
    answer = 0
    for i in range(1, n+1):
        if n%i == 0:
            answer += i
            print(answer)
    return answer

print(solution(12))