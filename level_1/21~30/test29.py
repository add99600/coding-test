# 표준 입력으로 두 정수 n과 m이 주어진다.

# n은 가로 길이,
# m은 세로 길이를 의미한다.

# 별(*) 문자를 사용하여
# 가로 길이가 n이고
# 세로 길이가 m인 직사각형을 출력한다.

# 제한 조건
# n과 m은 각각 1000 이하의 자연수이다.

# 입력 예
# 5 3

# 출력 예
# *****
# *****
# *****

a, b = map(int, input().strip().split(' '))

star = ""

for i in range(a):
  star += "*"

for j in range(b):
  print(star)