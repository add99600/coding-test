# 두 행렬 arr1과 arr2가 주어진다.
# 두 행렬은 행과 열의 크기가 같다.

# 같은 행, 같은 열의 값을 더한
# 새로운 행렬을 만들어 return하도록
# solution 함수를 완성한다.

# 제한 조건
# 행렬 arr1, arr2의 행과 열의 길이는 500을 넘지 않는다.

# 입출력 예
# arr1                 arr2                 return
# [[1,2],[2,3]]        [[3,4],[5,6]]        [[4,6],[7,9]]
# [[1],[2]]            [[3],[4]]            [[4],[6]]

# 예시 설명
# 각 위치의 원소를 더하여
# 새로운 행렬을 만든다.

def solution(arr1, arr2):
    answer = []
    for i in range(len(arr1)):
      row = []
      for j in range(len(arr1[i])):
        row.append(arr1[i][j] + arr2[i][j])
      answer.append(row)

    return answer