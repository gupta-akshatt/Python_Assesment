def anagrams(words):
    a=[]

    while words:
        f=words[0]
        group=[f]
        key=sorted(f)
        words.remove(f)

        for i in words[:]:
            if sorted(i)==key:
                group.append(i)
                words.remove(i)

        a.append(group)
    return a

print(anagrams(["eat","tea","tan","ate","nat","bat"]))
