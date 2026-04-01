# ["a","b","c"]	"abc"
def solution(arr):
    answer = ''
    for i in arr:
        answer += i
    return answer

result = solution(["a","b","c"])
print(result)