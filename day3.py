# 문자열 곱하기

# def solution(my_string, k):
#     answer = ''
#     for i in range(k):
#         answer += my_string
#     return answer

# 더 크게 합치기
# def solution(a, b):
#     answer = 0

#     strNum1 = str(a) + str(b)
#     strNum2 = str(b) + str(a)

#     formatStrNum1 = int(strNum1)
#     formatStrNum2 = int(strNum2)

#     answer = formatStrNum1 if formatStrNum1 > formatStrNum2 else formatStrNum2
    
#     return answer

# 두 수의 연산값 비교하기
# def solution(a, b):
    
#     answer = max(int(str(a) + str(b)), 2 * a * b)
#     return answer

# n의 배수
# def solution(num, n):
    
#     answer = 1 if num % n == 0 else 0
#     return answer

# 공배수
# def solution(number, n, m):
#     answer = 1 if number % n == 0 and number % m == 0 else 0
#     return answer

# 홀짝에 따라 다른 값 반환하기
# def solution(n):
#     answer = 0

#     if n % 2 == 0:
#         for i in range(n + 1):
#             if i % 2 != 0:
#                 continue
#             answer += i*i
#     else:
            
#         for i in range(n + 1):
#             if i % 2 == 0:
#                 continue

#             print(i)
#             answer += i
    
#     return answer

# 조건 문자열
def solution(ineq, eq, n, m):
    answer = 0
    if n > m and ineq ==">":
        answer = 1
    elif n < m and ineq == "<":
        answer = 1
    elif n == m and eq == "=":
        answer = 1

    return answer