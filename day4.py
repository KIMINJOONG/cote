# flag에 따라 다른 값 반환하기

# def solution(a, b, flag):
#     answer = a + b if flag else a - b
#     return answer

# 코드 처리하기
# def solution(code):
#     answer = ''
#     mode = 0
#     for idx in range(len(code)):
        
#         if code[idx] == "1":
#             mode = 1 if mode == 0 else 0

#         if mode == 0:
#             if code[idx] != "1" and idx % 2 == 0:
#                 answer += code[idx]
                
#         else:
#             if code[idx] != "1" and idx % 2 != 0:
#                 answer += code[idx]
                
        
#     answer = "EMPTY" if len(answer) == 0 else answer 
#     return answer


# 등차수열의 특정한 항만 더하기
# def solution(a, d, included):    
#     answer = 0
#     arr = [a]
#     for i in range(len(included)):
#         if i == 0: 
#             continue
#         arr.append(arr[i - 1] + d)
    
    
#     for i in range(len(included)):
#         if included[i]:
#             answer += arr[i]
#     return answer

# 주사위 게임 2

# def solution(a, b, c):
    
#     arr = [a, b, c]
#     arr.sort()
#     mode = 0 # 0 = 모두 다를때 , 1 = 하나라도 같을때
    
#     if a == b == c:
#         return (a + b + c) * (a**2 + b**2 + c**2) * (a**3 + b**3 + c**3)

#     for i in range(len(arr) - 1):
#         if arr[i] == arr[i + 1]:
#             mode = 1
#             break

#     return (a + b + c) * (a**2 + b**2 + c**2) if mode == 1 else a + b + c


# def solution(a, b, c):
#     check=len(set([a,b,c]))
#     if check==1:
#         return 3*a*3*(a**2)*3*(a**3)
#     elif check==2:
#         return (a+b+c)*(a**2+b**2+c**2)
#     else:
#         return (a+b+c)


