# 문자열 s가 주어진다.
# s는 하나 이상의 단어로 이루어져 있으며
# 단어들은 공백으로 구분된다.

# 각 단어마다 인덱스를 따로 계산한다.

# 단어에서
# 짝수 인덱스 문자 → 대문자
# 홀수 인덱스 문자 → 소문자
# 로 변환한다.

# 첫 글자는 인덱스 0이므로
# 짝수 인덱스로 처리하여 대문자가 된다.

# 예시
# s = "try hello world"

# "try"   → TrY
# "hello" → HeLlO
# "world" → WoRlD

# 결과
# "TrY HeLlO WoRlD"

# 위 규칙에 맞게 문자열을 변환하여
# return하도록 solution 함수를 완성한다.

def solution(s):
   answer = ""
   idx = 0
   for i in range(len(s)):
      if s[i] == " ":
         answer += " "
         idx = 0
      elif idx % 2 == 0:
         answer += s[i].upper()
         idx += 1
      else:
         answer += s[i].lower()
         idx += 1
   return answer