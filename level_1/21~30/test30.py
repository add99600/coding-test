# 배열 arr가 주어진다.
# arr의 각 원소는 0부터 9까지의 정수이다.

# 배열에서 연속적으로 같은 숫자가 나타나는 경우
# 하나만 남기고 나머지는 제거한다.

# 단, 제거 후에도 원래 배열의 순서는 유지해야 한다.

# 예시
# arr = [1, 1, 3, 3, 0, 1, 1]
# → [1, 3, 0, 1]

# arr = [4, 4, 4, 3, 3]
# → [4, 3]

# 연속적으로 나타나는 숫자를 제거한
# 새로운 배열을 return하도록
# solution 함수를 완성한다.

# 제한사항
# 배열 arr의 크기: 1,000,000 이하
# 배열 arr의 원소: 0 이상 9 이하의 정수

def solution(arr):
    answer = []
    for i in range(len(arr)-1):
      if arr[i] == arr[i+1]:
        pass
      else:
        answer.append(arr[i])
    answer.append(arr[-1])
    return answer