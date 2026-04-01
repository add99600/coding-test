# 학생들의 정수 번호가 담긴 배열 number가 주어진다.

# 서로 다른 학생 3명을 선택했을 때
# 세 학생의 번호 합이 0이 되면
# 이 세 명을 '삼총사'라고 한다.

# 배열에서 서로 다른 3명의 학생을 선택하여
# 합이 0이 되는 경우의 수를 구한다.

# 예시
# number = [-2, 3, 0, 2, -5]

# 가능한 조합 중
# (-2, 0, 2)
# (3, 2, -5)
# 두 가지가 있으므로 결과는 2이다.

# 제한사항
# 3 ≤ number의 길이 ≤ 13
# -1000 ≤ number의 각 원소 ≤ 1000
# 서로 다른 학생의 번호가 같을 수 있다.

# 위 조건에 맞게
# 삼총사를 만들 수 있는 방법의 수를
# return하도록 solution 함수를 완성한다.

def solution(number):
   answer = 0
   for i in range(len(number)):
      for j in range(i+1, len(number)):
         for k in range(j+1, len(number)):
            if number[i] + number[j] + number[k] == 0:
               answer += 1
   return answer