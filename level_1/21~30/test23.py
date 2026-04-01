# 자연수 n이 주어진다.

# 길이가 n이고,
# "수박수박수박..." 패턴을 유지하는 문자열을 만들어
# return하도록 solution 함수를 완성한다.

# 예를 들어,
# n이 4이면 "수박수박"을 return하고
# n이 3이면 "수박수"를 return한다.

# 제한 조건
# n은 10,000 이하의 자연수이다.

# 입출력 예
# n   return
# 3   "수박수"
# 4   "수박수박"

# 예시 설명
# 문자열은 "수박"이 반복되는 형태이며,
# 길이가 n이 되도록 만든다.

def solution(n):
    answer = ''
    for i in range(n):
        if i%2 == 0:
            answer += "수"
        else:
            answer += "박"
    return answer