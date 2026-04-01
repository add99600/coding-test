# 문자열 리스트 str_list에는 "u", "d", "l", "r" 네 개의 문자열이 여러 개 저장되어 있다.

# str_list에서 "l"과 "r" 중 먼저 나오는 문자열이 "l"이라면
# 해당 문자열을 기준으로 왼쪽에 있는 문자열들을
# 순서대로 담은 리스트를 반환한다.

# 먼저 나오는 문자열이 "r"이라면
# 해당 문자열을 기준으로 오른쪽에 있는 문자열들을
# 순서대로 담은 리스트를 반환한다.

# "l"이나 "r"이 없다면 빈 리스트를 반환한다.

# 제한사항
# 1 ≤ str_list의 길이 ≤ 20
# str_list는 "u", "d", "l", "r" 네 개의 문자열로 이루어져 있다.

# 입출력 예
# str_list               result
# ["u", "u", "l", "r"]   ["u", "u"]
# ["l"]                  []

# 입출력 예 설명

# 예제 1
# "r"보다 "l"이 먼저 나왔기 때문에
# "l"의 왼쪽에 있는 문자열들을 담은 리스트 ["u", "u"]를 반환한다.

# 예제 2
# "l"의 왼쪽에 문자열이 없기 때문에
# 빈 리스트를 반환한다.

def solution(str_list):
    answer = []
    for i in str_list:
        if i == "l":
            return answer

        elif i == "r":
            r_index = str_list.index("r")
            return str_list[r_index+1:]  

        answer.append(i)
    return []