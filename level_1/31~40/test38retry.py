# 문자열 s가 주어진다.

# 문자열을 왼쪽부터 하나씩 확인하면서
# 현재 문자와 같은 문자가 이전에 나왔는지 확인한다.

# 이전에 같은 문자가 없다면 -1을 결과에 넣는다.

# 이전에 같은 문자가 있다면
# 현재 위치와 가장 가까운 이전 위치의 차이를 계산하여 결과에 넣는다.

# 예시
# s = "banana"

# b → 처음 등장 → -1
# a → 처음 등장 → -1
# n → 처음 등장 → -1
# a → 2칸 앞에 a → 2
# n → 2칸 앞에 n → 2
# a → 가장 가까운 a는 2칸 앞 → 2

# 결과
# [-1, -1, -1, 2, 2, 2]

# 제한사항
# 1 ≤ s의 길이 ≤ 10,000
# s는 영어 소문자로만 이루어져 있다.

# 위 규칙에 맞게 결과 배열을 만들어
# return하도록 solution 함수를 완성한다.

def solution(s):
   answer = []
   last = {}

   for i in range(len(s)):
      if s[i] in last:
         answer.append(i - last[s[i]])
      else:
         answer.append(-1)
      
      last[s[i]] = i      # last에 위치 값을 넣어야 함

   return answer