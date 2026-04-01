# 문제 설명
# 문자열 my_string, overwrite_string과 정수 s가 주어집니다.
# 문자열 my_string의 인덱스 s부터 overwrite_string의 길이만큼을
# 문자열 overwrite_string으로 바꾼 문자열을 return 하는
# solution 함수를 작성해 주세요.
#
# 제한사항
# my_string와 overwrite_string은 숫자와 알파벳으로 이루어져 있습니다.
# 1 ≤ overwrite_string의 길이 ≤ my_string의 길이 ≤ 1,000
# 0 ≤ s ≤ my_string의 길이 - overwrite_string의 길이
#
# 입출력 예
# "He11oWor1d"      "lloWorl"   2   -> "HelloWorld"
# "Program29b8UYP"  "merS123"   7   -> "ProgrammerS123"
#
# 입출력 예 설명
# #1 my_string의 인덱스 2부터 "11oWor1"을 "lloWorl"로 변경 -> "HelloWorld"
# #2 my_string의 인덱스 7부터 "29b8UYP"을 "merS123"으로 변경 -> "ProgrammerS123"

def solution(my_string, overwrite_string, s):
    my_string = list(my_string)

    for i in range(len(overwrite_string)):
        my_string[s+i] = overwrite_string[i]

    answer = ''.join(my_string)  # 리스트를 문자열로 변환
    return answer

result = solution("He11oWor1d", "lloWorl", 2)
print(result)