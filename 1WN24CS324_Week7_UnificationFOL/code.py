def unify(psi1, psi2):
    if psi1 == psi2:
        return []

    if isinstance(psi1, str) and psi1.islower():
        if occurs_in(psi1, psi2):
            return "FAILURE"
        return [(psi2, psi1)]

    if isinstance(psi2, str) and psi2.islower():
        if occurs_in(psi2, psi1):
            return "FAILURE"
        return [(psi1, psi2)]

    if not isinstance(psi1, tuple) or not isinstance(psi2, tuple):
        return "FAILURE"

    if psi1[0] != psi2[0] or len(psi1) != len(psi2):
        return "FAILURE"

    subst = []
    e1 = list(psi1[1:])
    e2 = list(psi2[1:])

    for i in range(len(e1)):
        s = unify(e1[i], e2[i])
        if s == "FAILURE":
            return "FAILURE"
        if s:
            subst.extend(s)
            e1 = [apply_subst(term, s) for term in e1]
            e2 = [apply_subst(term, s) for term in e2]

    return subst


def occurs_in(var, expr):
    if var == expr:
        return True
    if isinstance(expr, tuple):
        return any(occurs_in(var, sub) for sub in expr[1:])
    return False


def apply_subst(expr, subst):
    for val, var in subst:
        if expr == var:
            return val
        if isinstance(expr, tuple):
            expr = (
                expr[0],
                *[apply_subst(sub, [(val, var)]) for sub in expr[1:]],
            )
    return expr


# Example 1: Successful Unification
expr1 = ("Eats", "x", "Apple")
expr2 = ("Eats", "Riya", "y")

result = unify(expr1, expr2)
print("Example 1 Result:", result)

# Example 2: Predicate Mismatch Failure
expr3 = ("Knows", "John", "x")
expr4 = ("Loves", "John", "x")

result2 = unify(expr3, expr4)
print("Example 2 Result:", result2)
