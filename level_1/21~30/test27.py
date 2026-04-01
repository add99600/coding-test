# 문자열 s가 주어진다.

# s의 길이가 4 또는 6인지 확인한다.
# 그리고 s가 숫자로만 구성되어 있는지 확인한다.

# 위 두 조건을 모두 만족하면 True를,
# 하나라도 만족하지 않으면 False를 return하도록
# solution 함수를 완성한다.

# 제한 사항
# s의 길이는 1 이상 8 이하이다.
# s는 영문 알파벳 대소문자 또는 0~9 숫자로 이루어져 있다.

# 입출력 예
# s       return
# "a234"  False
# "1234"  True

# 예시 설명
# "a234"는 숫자가 아닌 문자가 포함되어 있으므로 False
# "1234"는 길이가 4이고 숫자로만 구성되어 있으므로 True

def solution(s):
    str_list = []
    s_len = len(list(s))
    for i in s:
        if i.isnumeric():
            str_list.append(1)
        else:
            str_list.append(0) 

    if len(set(str_list)) == 1 and s_len == 4:
        return True
    elif len(set(str_list)) == 1 and s_len == 6:
        return True
    elif len(set(str_list)) == 2:
        return False
    else:
        return False