# 정수 리스트 num_list와 정수 n이 주어질 때,
# num_list의 첫 번째 원소부터 n 번째 원소까지의
# 모든 원소를 담은 리스트를 return하도록
# solution 함수를 완성한다.

# 제한사항
# 2 ≤ num_list의 길이 ≤ 30
# 1 ≤ num_list의 원소 ≤ 9
# 1 ≤ n ≤ num_list의 길이

# 입출력 예
# num_list               n    result
# [2, 1, 6]              1    [2]
# [5, 2, 1, 7, 5]        3    [5, 2, 1]

# 입출력 예 설명

# 예제 1
# [2, 1, 6]의 첫 번째 원소부터
# 첫 번째 원소까지의 모든 원소는 [2]이다.

# 예제 2
# [5, 2, 1, 7, 5]의 첫 번째 원소부터
# 세 번째 원소까지의 모든 원소는 [5, 2, 1]이다.

def solution(num_list, n):
    answer = num_list[:n]
    return answer