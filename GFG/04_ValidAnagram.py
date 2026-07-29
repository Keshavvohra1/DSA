s1="geeksdsfdsfg"
s2="kseegg"

''' Approach 1
dic1={}
if len(s1)!=len(s2):
    print("not same")
else:
    for ch in s1:
        dic1[ch]=dic1.get(ch,0)+1
    print(dic1)
    dic2={}
    for ch in s2:
        dic2[ch]=dic2.get(ch,0)+1
    if dic2==dic1:
        print("same")
    else:
        print("not same")
'''

s1 = "geeksdsfdsfg"
s2 = "kseegg"

if len(s1) != len(s2):
    print(False)
else:
    dic = {}

    for ch in s1:
        dic[ch] = dic.get(ch, 0) + 1

    for ch in s2:
        dic[ch] = dic.get(ch, 0) - 1

    for value in dic.values():
        if value != 0:
            print(False)
            break
    else:
        print(True)