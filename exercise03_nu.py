def solution(ids):
    updated_list = []
    for item in ids:
      if item not in updated_list:
        updated_list.append(item)
    return updated_list

print(solution([4,2,4,1]))