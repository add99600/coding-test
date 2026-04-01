# 최대 5명씩 탑승 가능한 놀이기구를 타기 위해
# 줄을 서 있는 사람들의 이름이 담긴
# 문자열 리스트 names가 주어진다.

# 앞에서부터 5명씩 묶은 그룹을 만든다.

# 각 그룹에서 가장 앞에 서 있는 사람들의
# 이름을 담은 리스트를 return하도록
# solution 함수를 완성한다.

# 마지막 그룹의 인원이 5명이 되지 않더라도
# 가장 앞에 있는 사람의 이름은 반드시 포함한다.

# 제한사항
# 5 ≤ names의 길이 ≤ 30
# 1 ≤ names의 각 원소의 길이 ≤ 10
# names의 원소는 영어 알파벳 소문자로만 이루어져 있다.

# 입출력 예
# names
# ["nami", "ahri", "jayce", "garen", "ivern", "vex", "jinx"]

# result
# ["nami", "vex"]

# 입출력 예 설명
# 앞에서부터 5명씩 묶으면
# ["nami", "ahri", "jayce", "garen", "ivern"],
# ["vex", "jinx"]
# 이렇게 두 그룹이 된다.

# 각 그룹의 가장 앞에 서 있는 사람들의 이름은
# ["nami", "vex"] 이다.

def solution(names):
    answer = []
    for i in range(len(names)):
        if i%5 == 0:
            answer.append(names[i])
    
    return answer