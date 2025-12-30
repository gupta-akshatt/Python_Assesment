def fun1(s: str):
    s=s.replace(".","").lower()
    a=s.split()

    tot=len(a)
    b=""
    for i in a:
        if len(i)>len(b):
            b=i
    unique_words=sorted(list(set(a)))

    return tot, b, unique_words

print(fun1("python is great and python is fun."))