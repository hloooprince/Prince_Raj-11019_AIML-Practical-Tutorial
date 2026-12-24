# Practical 16: Semantic Network & Forward Chaining
facts = {"dog": ["is_a:mammal"], "mammal": ["has:fur", "is_a:animal"], "animal": ["can:breathe"]}
known = {"dog"}

def infer(start):
    inferred = set(facts.get(start, []))
    changed = True
    while changed:
        changed = False
        for rel in list(inferred):
            if rel.startswith("is_a:"):
                parent = rel.split(":")[1]
                for f in facts.get(parent, []):
                    if f not in inferred:
                        inferred.add(f); changed = True
    return inferred

print("Inferred facts for dog:", infer("dog"))
