# 2자리 이상의 정수 number가 주어집니다. 
# 주어진 코드는 이 수를 2자리씩 자른 뒤, 자른 수를 모두 더해서 그 합을 출력하는 코드입니다. 
# 코드가 올바르게 작동하도록 한 줄을 수정해 주세요.

# 제한사항
# 10 ≤ number ≤ 2,000,000,000
# number의 자릿수는 2의 배수입니다.

# 입력 4859
# 출력 107
# 입력 29
# 출력 29

number = int(input())

answer = 0

while number > 0:
    answer += number % 100
    number //= 100

print(answer)