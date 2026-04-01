# 정수 num이 주어진다.

# 다음 작업을 num이 1이 될 때까지 반복한다.
# 1) num이 짝수이면 2로 나눈다.
# 2) num이 홀수이면 3을 곱하고 1을 더한다.

# 위 작업을 몇 번 반복해야 1이 되는지
# 그 횟수를 return하도록 solution 함수를 완성한다.

# 단,
# num이 1이면 0을 return한다.
# 작업을 500번 반복할 때까지 1이 되지 않으면 -1을 return한다.

# 제한 사항
# num은 1 이상 8,000,000 미만인 정수이다.

# 입출력 예
# n       result
# 6       8
# 16      4
# 626331  -1

# 예시 설명
# 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1
# 총 8번 반복하므로 8을 return한다.

# 16 → 8 → 4 → 2 → 1
# 총 4번 반복하므로 4를 return한다.

# 626331은 500번을 반복해도 1이 되지 않으므로
# -1을 return한다.

def solution(num):
    count = 0
    while count < 500:
        if num == 1:
            return count
        elif num % 2 == 0:
            num = num // 2
        elif num % 2 == 1:
            num = num*3+1
        count += 1

    if num != 1:
        return  -1
    return count