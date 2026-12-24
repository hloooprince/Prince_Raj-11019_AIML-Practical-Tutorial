# Practical 15: Simple Resolution & Unification Demo
def unify(a, b, subs=None):
    subs = {} if subs is None else dict(subs)
    if a == b: return subs
    if a.islower() and len(a) == 1: subs[a] = b; return subs
    if b.islower() and len(b) == 1: subs[b] = a; return subs
    return None

def resolve(c1, c2):
    for l in c1:
        neg = l[1:] if l.startswith("~") else "~" + l
        if neg in c2:
            return (c1 - {l}) | (c2 - {neg})
    return None

print("Unify(x, John):", unify("x", "John"))
print("Resolve({'~P', 'Q'}, {'P'}):", resolve({"~P", "Q"}, {"P"}))
