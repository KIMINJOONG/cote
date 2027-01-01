# 수 조작하기 1
# def solution(n, control):
#     for char in control:
#         if char == "w":
#             n += 1
#         elif char == "s":
#             n -= 1
#         elif char == "d":
#             n += 10
#         elif char == "a":
#             n -= 10
#     return n

# def solution(n, control):
#     answer = n
#     c = { 'w':1, 's':-1, 'd':10, 'a':-10}
#     for i in control:
#         answer += c[i]
#     return answer

# 수 조작하기 2
# def solution(numLog):
#     answer = ''

#     for idx in range(len(numLog)):
#         if idx == 0:
#             continue

#         diff = - (numLog[idx - 1] - numLog[idx])

#         if diff == 1:
#             answer += "w"
#         elif diff == -1:
#             answer += "s"
#         elif diff == 10:
#             answer += "d"
#         elif diff == -10:
#             answer += "a"

        
#     return answer


# 수열과 구간 쿼리 3
# def solution(arr, queries):
#     for query in queries:
#         arr[query[0]], arr[query[1]] = arr[query[1]] , arr[query[0]]
#     return arr

# def solution(arr, queries):
#     for a,b in queries:
#         arr[a],arr[b]=arr[b],arr[a]
#     return arr


# 수열과 구간 쿼리 2
def solution(arr, queries):
    answer = []
    return answer