# 문제 설명
# 상우가 사용하는 가습기에는 "auto", "target", "minimum"의 세 가지 모드가 있습니다.
# 가습기의 가습량은 0~5단계로 구분되며 각 모드 별 동작 방식은 다음과 같습니다.
#
# "auto" 모드
# 습도가 0 이상 10 미만인 경우 : 5단계
# 습도가 10 이상 20 미만인 경우 : 4단계
# 습도가 20 이상 30 미만인 경우 : 3단계
# 습도가 30 이상 40 미만인 경우 : 2단계
# 습도가 40 이상 50 미만인 경우 : 1단계
# 습도가 50 이상인 경우 : 0단계
#
# "target" 모드
# 습도가 설정값 미만일 경우 : 3단계
# 습도가 설정값 이상일 경우 : 1단계
#
# "minimum" 모드
# 습도가 설정값 미만일 경우 : 1단계
# 습도가 설정값 이상일 경우 : 0단계
#
# 제한사항
# mode_type은 "auto", "target", "minimum" 세 가지 중 하나의 값을 갖습니다.
# 0 ≤ humidity, val_set ≤ 100
#
# 입출력 예
# "auto"    23    45    -> 3
# "target"  41    40    -> 1
# "minimum" 10    34    -> 1
#
# 입출력 예 설명
# #1 auto모드이며 습도 23은 20~30 구간이므로 3단계
# #2 target모드이며 설정값 이상이므로 1단계
# #3 minimum모드이며 설정값 미만이므로 1단계

def func1(humidity, val_set):
    if humidity < val_set:
        return 3

    return 1

def func2(humidity):
    if humidity >= 50:
        return 0
    elif humidity >= 40:
        return 1
    elif humidity >= 30:
        return 2
    elif humidity >= 20:
        return 3
    elif humidity >= 10:
        return 4
    elif 0 < humidity <10:
        return 5
    
        


def func3(humidity, val_set):
    if humidity < val_set:
        return 1
    return 0


def solution(mode_type, humidity, val_set):
    answer = 0
    if mode_type == "auto":
        answer = func2(humidity)

    elif mode_type == "target":
        answer = func1(humidity, val_set)

    elif mode_type == "minimum":
        answer = func3(humidity, val_set)

    return answer