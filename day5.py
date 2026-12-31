# 원소들의 곱과 합
# def solution(num_list):
#     sum = 0
#     multiply = 1
#     for num in num_list:
#         print(num)
#         sum += num
#         multiply *= num

#     print(sum, multiply)
    
#     answer = 0 if multiply > sum**2 else 1
#     return answer

# 이어 붙인 수
# def solution(num_list):
#     odd = ""
#     even = ""
#     for num in num_list:
#         if num % 2 == 0:
#             even += str(num)
#         else:
#             odd += str(num)

#     answer = int(odd) + int(even)
#     return answer

# 마지막 두 원소
# def solution(num_list):
#     answer = list(num_list)
#     last_num = num_list[-1]
#     last_last_num = num_list[-2]
#     if last_num > last_last_num:
#         answer.append(last_num - last_last_num)
#     else:
#         answer.append(last_num * 2)
#     return answer