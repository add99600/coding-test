# 정수 배열 numbers와 정수 n이 매개변수로 주어진다.

# numbers의 원소를 앞에서부터 하나씩 더해 나간다.

# 누적합이 n보다 커지는 순간,
# 그때까지 더했던 원소들의 합을 return하도록
# solution 함수를 작성한다.

# 제한사항
# 1 ≤ numbers의 길이 ≤ 100
# 1 ≤ numbers의 원소 ≤ 100
# 0 ≤ n < numbers의 모든 원소의 합

# 입출력 예
# numbers                         n     result
# [34, 5, 71, 29, 100, 34]        123    139
# [58, 44, 27, 10, 100]           139    239

# 입출력 예 설명

# 예제 1
# numbers를 앞에서부터 더해가면:
# 34 → 34
# 34 + 5 → 39
# 39 + 71 → 110
# 110 + 29 → 139
# 139는 n(123)보다 크므로 139를 return한다.

# 예제 2
# 58 + 44 + 27 + 10 = 139
# 139는 n(139)보다 크지 않다.
# 마지막 원소 100을 더하면 239가 되고,
# 239는 n보다 크므로 239를 return한다.

def solution(numbers, n):
    answer = 0
    for i in numbers:
        answer+=i
        if answer > n:
            return answer
