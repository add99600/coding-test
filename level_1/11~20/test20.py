# 문자열 s가 주어진다.

# s의 가운데 글자를 반환하도록
# solution 함수를 완성한다.

# 문자열의 길이가 홀수라면
# 가운데 한 글자를 반환한다.

# 문자열의 길이가 짝수라면
# 가운데 두 글자를 반환한다.

# 제한사항
# s의 길이는 1 이상 100 이하이다.

# 입출력 예
# s        return
# "abcde"  "c"
# "qwer"   "we"

# 예시 설명
# "abcde"는 길이가 5이므로
# 가운데 글자 "c"를 반환한다.

# "qwer"는 길이가 4이므로
# 가운데 두 글자 "we"를 반환한다.

def solution(s):
    if len(s) % 2 == 1:
        middle = len(s)//2
        return s[middle]
    else:
        middle = len(s)//2
        return s[middle-1:middle+1]