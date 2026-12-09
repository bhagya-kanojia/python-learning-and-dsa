# Add anagram checker using dictionary frequency counting

def is_anagram(s1:str, s2:str):
    s1 = s1.lower()
    s2 = s2.lower()
    d = {}
    if len(s1)!=len(s2):return False

    for i in range(len(s1)):
        if s1[i] not in d  :
            d[s1[i]] = [0,0]
        if s2[i] not in d :
            d[s2[i]] = [0,0]
        d[s1[i]][0] += 1
        d[s2[i]][1] += 1
    for i in d:
        if d[i][0] != d[i][1]:
            return False
    return True

inp1 = input("Enter string 1 : ")
inp2 = input("Enter string 2 : ")
print(is_anagram(inp1, inp2))