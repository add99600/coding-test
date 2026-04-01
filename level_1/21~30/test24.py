# 두 정수 left와 right가 주어진다.

# left부터 right까지의 모든 정수에 대해
# 약수의 개수를 구한다.

# 약수의 개수가 짝수이면 해당 수를 더하고,
# 약수의 개수가 홀수이면 해당 수를 뺀다.

# 최종 계산된 값을 return하도록
# solution 함수를 완성한다.

# 제한사항
# 1 ≤ left ≤ right ≤ 1,000

# 입출력 예
# left  right  result
# 13    17     43
# 24    27     52

# 예시 설명
# 13: 약수 2개 → 더함
# 14: 약수 4개 → 더함
# 15: 약수 4개 → 더함
# 16: 약수 5개 → 뺌
# 17: 약수 2개 → 더함
# 결과: 13 + 14 + 15 - 16 + 17 = 43

# 24: 약수 8개 → 더함
# 25: 약수 3개 → 뺌
# 26: 약수 4개 → 더함
# 27: 약수 4개 → 더함
# 결과: 24 - 25 + 26 + 27 = 52

def solution(left, right):
    answer = 0
    for i in range(left, right+1): # left부터 right까지의 모든 정수
        count = 0
        for j in range(1, i+1): # 약수 개수 구하기
            if i % j == 0:
                count += 1
            else:
                pass

        if count % 2 == 0:
            answer += i
        else:
            answer -= i

    return answer