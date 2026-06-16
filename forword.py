facts = {"A", "B"}
rules = [
    ({"A", "B"}, "C"),
    ({"C"}, "D")
]

inferred = set(facts)

changed = True
while changed:
    changed = False
    for condition, result in rules:
        if condition.issubset(inferred) and result not in inferred:
            inferred.add(result)
            changed = True

print("Inferred Facts:", inferred)