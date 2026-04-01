# 문제 설명
# boolean 변수 x1, x2, x3, x4가 매개변수로 주어질 때
# 다음 논리식의 결과(true / false)를 return 하는
# solution 함수를 작성해 주세요.
#
# (x1 ∨ x2) ∧ (x3 ∨ x4)
#
# ∨ : OR (둘 중 하나라도 true면 true)
# ∧ : AND (둘 다 true여야 true)
#
# 입출력 예
# x1    x2    x3    x4    result
# false true  true  true  true
# true  false false false false
#
# 입출력 예 설명
# 예제 1
# (F ∨ T) ∧ (T ∨ T)
# = T ∧ T
# = T
#
# 예제 2
# (T ∨ F) ∧ (F ∨ F)
# = T ∧ F
# = F
#
# ∨과 ∧의 진리표
# x  y   x∨y  x∧y
# T  T    T    T
# T  F    T    F
# F  T    T    F
# F  F    F    F

def solution(x1, x2, x3, x4):
    answer = True
    set1 = x1 or x2
    set2 = x3 or x4
    answer = set1 and set2
    return answer