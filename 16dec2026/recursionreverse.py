def fn__rec(data):
    if len(data)<=1:
        return data
    return fn__rec(data[1:])+[data[0]]
data=["h","e","l","l","o"]
op=fn__rec(data)
print(op)