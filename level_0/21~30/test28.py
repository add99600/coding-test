# 문제 설명
# 양의 정수 n이 매개변수로 주어질 때,
# n이 홀수라면 n 이하의 홀수인 모든 양의 정수의 합을 return 하고
# n이 짝수라면 n 이하의 짝수인 모든 양의 정수의 제곱의 합을 return 하는
# solution 함수를 작성해 주세요.
#
# 제한사항
# 1 ≤ n ≤ 100
#
# 입출력 예
# n   result
# 7   16
# 10  220
#
# 입출력 예 설명
# #1 n이 7로 홀수이므로 7 이하의 홀수 1, 3, 5, 7의 합인 16을 return 합니다.
# #2 n이 10으로 짝수이므로 10 이하의 짝수 2, 4, 6, 8, 10의 제곱의 합
#    4 + 16 + 36 + 64 + 100 = 220을 return 합니다.
def solution(n):
	answer = 0
	if(n%2 == 0):
		for i in range(1,n+1):
			if (i%2 == 0):
				answer += i**2
			else:
				pass
	else:
		for i in range(1,n+1):
			if (i%2 == 1):
				answer += i
			else:
				pass
	return answer
