# 놀이기구의 이용료 price,
# 현재 가지고 있는 금액 money,
# 이용 횟수 count가 주어진다.

# 놀이기구를 n번째 이용할 때마다
# 이용료는 price * n 이 된다.

# count번 이용했을 때의 총 이용 금액을 구한 뒤,
# 현재 가진 money와 비교하여
# 부족한 금액을 return하도록 solution 함수를 완성한다.

# 단, 금액이 부족하지 않으면 0을 return한다.

# 제한사항
# 1 ≤ price ≤ 2,500
# 1 ≤ money ≤ 1,000,000,000
# 1 ≤ count ≤ 2,500

# 입출력 예
# price  money  count  result
# 3      20     4      10

# 예시 설명
# 총 이용 금액 = 3 + 6 + 9 + 12 = 30
# 현재 가진 금액 20에서 10이 부족하므로
# 10을 return한다.

def solution(price, money, count):
    answer = 0
    for i in range(1, count+1):
        answer += price * i

    if money <= answer:
        answer = answer - money
    else:
        answer = 0
    return answer