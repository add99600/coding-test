# 정수 배열 arr와 2차원 정수 배열 queries가 주어진다.
# queries의 각 원소는 하나의 query이며 [s, e] 형태이다.

# 각 query마다
# s ≤ i ≤ e 를 만족하는 모든 i에 대해
# arr[i]에 1을 더한다.

# 모든 queries를 순서대로 처리한 후의
# arr를 return하도록 solution 함수를 완성한다.

# 제한사항
# 1 ≤ arr의 길이 ≤ 1,000
# 0 ≤ arr의 원소 ≤ 1,000,000
# 1 ≤ queries의 길이 ≤ 1,000
# 0 ≤ s ≤ e < arr의 길이

# 입출력 예
# arr                 queries                      result
# [0, 1, 2, 3, 4]     [[0,1],[1,2],[2,3]]         [1, 3, 4, 4, 4]

# 입출력 예 설명

# 초기 상태
# [0, 1, 2, 3, 4]

# 첫 번째 query [0,1]
# i가 0부터 1까지이므로 arr[0], arr[1]에 1을 더한다.
# → [1, 2, 2, 3, 4]

# 두 번째 query [1,2]
# i가 1부터 2까지이므로 arr[1], arr[2]에 1을 더한다.
# → [1, 3, 3, 3, 4]

# 세 번째 query [2,3]
# i가 2부터 3까지이므로 arr[2], arr[3]에 1을 더한다.
# → [1, 3, 4, 4, 4]

# 최종 결과는 [1, 3, 4, 4, 4]이다.
def solution(arr, queries):
    answer = arr
    for i in queries:
        a = i[0]
        b = i[1]
        for i in range(a, b+1):
            answer[i]+=1


    return answer