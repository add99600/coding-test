# 자연수를 담은 배열 arr와
# 자연수 divisor가 주어진다.

# arr의 각 원소 중에서
# divisor로 나누어 떨어지는 원소들만 찾는다.

# 나누어 떨어지는 원소들을
# 오름차순으로 정렬한 배열을 return한다.

# 만약 divisor로 나누어 떨어지는 원소가
# 하나도 없다면 [-1]을 return한다.

# 제한사항
# arr은 자연수를 담은 길이 1 이상인 배열이다.
# arr의 모든 원소는 서로 다르다.
# divisor는 자연수이다.

# 입출력 예
# arr             divisor   return
# [5, 9, 7, 10]   5         [5, 10]
# [2, 36, 1, 3]   1         [1, 2, 3, 36]
# [3, 2, 6]       10        [-1]

# 예시 설명
# 예제 1
# 5로 나누어 떨어지는 원소는 5와 10이다.
# 오름차순 정렬하면 [5, 10]이다.

# 예제 2
# 모든 원소가 1로 나누어 떨어진다.
# 오름차순 정렬하면 [1, 2, 3, 36]이다.

# 예제 3
# divisor로 나누어 떨어지는 원소가 없으므로
# [-1]을 return한다.

def solution(arr, divisor):
    answer = []
    for i in range(len(arr)):
        if arr[i] % divisor == 0:
            answer.append(arr[i])
    
    answer.sort()

    if answer == []:
        answer.append(-1)
    
    return answer