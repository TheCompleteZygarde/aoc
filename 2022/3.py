print(sum([1+__import__("string").ascii_letters.index(list(set(t[(a:=len(t.strip())//2):])&set(t[:a]))[0])for t in open("input_day3.txt")]))

l=open("input_day3.txt").readlines()
print(sum([1+__import__("string").ascii_letters.index(list(set(t.strip())&set(l[i*3+1])&set(l[i*3+2]))[0])for i,t in enumerate(l[::3])]))

