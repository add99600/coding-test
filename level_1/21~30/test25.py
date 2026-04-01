# 문자열 s가 주어진다.

# s에 나타나는 문자를
# 큰 것부터 작은 순으로 정렬하여
# 새로운 문자열을 만들어 return하도록
# solution 함수를 완성한다.

# 단,
# s는 영문 대소문자로만 이루어져 있으며,
# 정렬 시 대문자는 소문자보다 작은 것으로 간주한다.
# (예: 'Z' < 'a')

# 제한 사항
# s의 길이는 1 이상이다.

# 입출력 예
# s          return
# "Zbcdefg"  "gfedcbZ"

# 예시 설명
# 문자들을 내림차순으로 정렬하면
# "gfedcbZ"가 된다.

def solution(s):
    answer = list(s)
    answer = sorted(answer, reverse=True)
    answer = ''.join(answer)
    
    return answer