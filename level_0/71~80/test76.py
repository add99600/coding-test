# 정수 리스트 num_list가 주어진다.
# 가장 첫 번째 원소를 1번 원소라고 할 때,
# 홀수 번째 원소들의 합과
# 짝수 번째 원소들의 합 중
# 더 큰 값을 return하도록 solution 함수를 완성한다.
# 두 값이 같을 경우 그 값을 return한다.

# 제한사항
# 5 ≤ num_list의 길이 ≤ 50
# -9 ≤ num_list의 원소 ≤ 9

# 입출력 예
# num_list                  result
# [4, 2, 6, 1, 7, 6]        17
# [-1, 2, 5, 6, 3]          8

# 입출력 예 설명

# 예제 1
# 홀수 번째 원소들의 합은 4 + 6 + 7 = 17
# 짝수 번째 원소들의 합은 2 + 1 + 6 = 9
# 따라서 17을 return한다.

# 예제 2
# 홀수 번째 원소들의 합은 -1 + 5 + 3 = 7
# 짝수 번째 원소들의 합은 2 + 6 = 8
# 따라서 8을 return한다.

def solution(num_list):
    answer = 0
    holl = 0
    chack = 0
    for i in range(len(num_list)):
        if i%2 == 0:
            chack += num_list[i]    
        elif i%2 == 1:
            holl += num_list[i]
    
    if holl>chack:
        return holl
    elif holl<chack:
        return chack
    else:
        return holl

    return answer