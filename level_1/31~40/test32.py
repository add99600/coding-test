# 숫자로 이루어진 문자열 t와 p가 주어진다.

# t에서 p와 길이가 같은 부분 문자열을 모두 만든다.

# 각 부분 문자열이 나타내는 숫자가
# p가 나타내는 숫자보다 작거나 같은 경우의 개수를 센다.

# 예시
# t = "3141592"
# p = "271"

# 길이가 3인 부분 문자열
# 314, 141, 415, 159, 592

# 이 중 271보다 작거나 같은 값은
# 141, 159 → 총 2개

# 따라서 결과는 2가 된다.

# 제한사항
# 1 ≤ p의 길이 ≤ 18
# p의 길이 ≤ t의 길이 ≤ 10,000
# t와 p는 숫자로만 이루어진 문자열이다.
# 0으로 시작하지 않는다.

# 위 조건을 만족하도록
# solution 함수를 완성한다.

def solution(t, p):
   answer = 0
   str_list = []
   for i in range(len(t) - len(p) + 1):
      list_one = ""
      for a in range(len(p)):
         list_one += t[i + a]
      str_list.append(list_one)
   
   for j in str_list:
      if int(j) <= int(p):
         answer += 1
   return answer

print(solution("3141592", "271"))
#