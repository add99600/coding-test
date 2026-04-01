# 명함들의 가로(w), 세로(h) 길이가 담긴
# 2차원 배열 sizes가 주어진다.

# 각 명함은 가로와 세로를 서로 바꿔서
# 회전하여 넣을 수 있다.

# 모든 명함이 들어갈 수 있도록
# 지갑의 가로와 세로 크기를 정해야 한다.

# 방법
# 각 명함에 대해
# 더 긴 길이를 가로로,
# 더 짧은 길이를 세로로 맞춘다.

# 그렇게 맞춘 뒤
# 가로 길이 중 최댓값
# 세로 길이 중 최댓값을 구한다.

# 이 두 값을 곱하면
# 모든 명함이 들어갈 수 있는
# 가장 작은 지갑의 크기가 된다.

# 예시
# sizes = [[60,50],[30,70],[60,30],[80,40]]

# 회전 정렬
# [60,50]
# [70,30]
# [60,30]
# [80,40]

# 가로 최대 = 80
# 세로 최대 = 50

# 결과 = 80 * 50 = 4000

# 제한사항
# 1 ≤ sizes 길이 ≤ 10,000
# 1 ≤ w, h ≤ 1,000

# 위 규칙에 맞게
# 지갑의 최소 크기를 return하도록
# solution 함수를 완성한다.

def solution(sizes):
   answer = 0
   sort_list = []
   garo = []
   sero = []
   for i in sizes:
      if i[0] > i[1]:
         sort_list.append([i[0],i[1]])
      else:
         sort_list.append([i[1],i[0]])
   
   for i in range(len(sort_list)):
      garo.append(sort_list[i][0])
      sero.append(sort_list[i][1])
   
   garo.sort()
   sero.sort()

   answer = garo[-1] * sero[-1]

   return answer