# 덧셈식 출력하기
# a, b = map(int, input().strip().split(' '))
# print(f"{a} + {b} = {a + b}")

# 문자열 붙여서 출력하기
# str1, str2 = input().strip().split(' ')
# print(str1 + str2)

# 문자열 돌리기
# str = input()

# for char in str:
#     print(char)

# 홀짝 구분하기
# a = int(input())
# print(f"{a} is even" if a % 2 == 0 else f"{a} is odd")

# 문자열 겹쳐쓰기
# def solution(my_string, overwrite_string, s):
#     overwrite_stringLength = len(overwrite_string)
    
#     answer = my_string[:s] + overwrite_string + my_string[s + overwrite_stringLength:]
#     return answer


# 문자열 섞기
# def solution(str1, str2):

#     str1Length = len(str1)
#     str2Length = len(str2)

#     length = str1Length if str1Length > str2Length else str2Length

    

#     answer = ''

#     for i in range(length):
#         if str1[i] != None:
#             answer += str1[i]

#         if str2[i] != None:
#             answer += str2[i]

#     return answer


# 문자 리스트를 문자열로 변환하기

# def solution(arr):
#     answer = ''.join(arr)
#     return answer

# print(solution(['a', 'b', 'c']))