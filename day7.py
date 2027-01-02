
# 수열과 구간 쿼리 2
# def solution(arr, queries):
#     answer = []
#     for s, e, k in queries: 
#         final_num = -1
#         for i in range(s, e + 1):
#             if arr[i] > k:
#                 if final_num == -1 or final_num > arr[i]:
#                     final_num = arr[i]
#         answer.append(final_num)
#     return answer

# 수열과 구간 쿼리 4
# def solution(arr, queries):
#     answer = []
#     for s,e,k in queries:
#         for i in range(s, e + 1):

#             if i % k == 0:
#                 arr[i] = arr[i] + 1
    
#     return arr

# 배열 만들기 2
# def solution(l, r):
#     answer = []
#     for i in range(l, r + 1):
#         if set(str(i)) <= {"0", "5"}:
#             answer.append(i)
            

#     if not answer:
#         return [-1]
#     return answer