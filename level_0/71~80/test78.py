# 오늘 해야 할 일이 담긴 문자열 배열 todo_list와
# 각각의 일을 지금 마쳤는지를 나타내는 boolean 배열 finished가
# 매개변수로 주어진다.

# finished[i]가 true이면
# todo_list[i]의 일을 마친 것이고,

# finished[i]가 false이면
# todo_list[i]의 일을 아직 마치지 못한 것이다.

# todo_list에서 아직 마치지 못한 일들만
# 순서대로 담은 문자열 배열을 return하도록
# solution 함수를 작성한다.

# 제한사항
# 1 ≤ todo_list의 길이 ≤ 100
# 2 ≤ todo_list의 각 원소의 길이 ≤ 20
# todo_list의 원소는 영소문자로만 이루어져 있다.
# todo_list의 원소는 모두 서로 다르다.
# finished[i]는 true 또는 false이다.
# 아직 마치지 못한 일이 적어도 하나 존재한다.

# 입출력 예
# todo_list
# ["problemsolving", "practiceguitar", "swim", "studygraph"]

# finished
# [true, false, true, false]

# result
# ["practiceguitar", "studygraph"]

# 입출력 예 설명
# "problemsolving"과 "swim"은 이미 마쳤고,
# "practiceguitar"와 "studygraph"는 아직 마치지 못했다.
# 따라서 순서대로 ["practiceguitar", "studygraph"]를 return한다.

def solution(todo_list, finished):
    answer = []
    for i in range(len(finished)):
        if finished[i]: # true
            pass
        else:
            answer.append(todo_list[i])
    return answer