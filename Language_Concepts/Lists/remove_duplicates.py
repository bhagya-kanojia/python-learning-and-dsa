# Add duplicate removal using loops
def remove_duplicates(num:list, an:list):
    for i in num:
        if i not in an:
            an.append(i)
    return an

numbers = [4, 7, 4, 9, 7, 2, 9, 5]
ans =[]

ans = remove_duplicates(numbers, ans)

print(ans)