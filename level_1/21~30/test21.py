# 정수를 저장한 배열 arr이 주어진다.

# arr에서 가장 작은 수를 제거한
# 새로운 배열을 return하도록 solution 함수를 완성한다.

# 단,
# 가장 작은 수를 제거한 결과가 빈 배열이라면
# [-1]을 return한다.

# 제한 조건
# arr은 길이 1 이상인 배열이다.
# arr의 모든 원소는 서로 다르다.

# 입출력 예
# arr            return
# [4,3,2,1]      [4,3,2]
# [10]           [-1]

# 예시 설명
# [4,3,2,1]에서 가장 작은 수 1을 제거하면
# [4,3,2]가 된다.

# [10]에서 10을 제거하면 빈 배열이 되므로
# [-1]을 return한다.

def solution(arr):
    if len(arr) == 1:
        return [-1]
    else:
        min_result = min(arr)
        min_index = arr.index(min_result)
        del arr[min_index]
        return arr