import itertools

def is_variable(term):
    return isinstance(term, str) and term[0].islower()

def parse_atom(atom_str):
    pred, args = atom_str[:-1].split("(")
    return pred.strip(), [a.strip() for a in args.split(",")]

def format_atom(pred, args):
    return f"{pred}({', '.join(args)})"

def substitute(theta, atom_str):
    pred, args = parse_atom(atom_str)
    new_args = [theta.get(arg, arg) for arg in args]
    return format_atom(pred, new_args)

def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if "(" in x and "(" in y:
        pred_x, args_x = parse_atom(x)
        pred_y, args_y = parse_atom(y)
        if pred_x != pred_y or len(args_x) != len(args_y):
            return None
        for ax, ay in zip(args_x, args_y):
            theta = unify(ax, ay, theta)
            if theta is None:
                return None
        return theta
    return None

def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if x in theta:
        return unify(var, theta[x], theta)
    new_theta = theta.copy()
    new_theta[var] = x
    return new_theta

counter = itertools.count(1)

def standardize_variables(rule):
    premises, conclusion = rule
    mapping = {}
    idx = next(counter)
    
    def rename(atom_str):
        pred, args = parse_atom(atom_str)
        new_args = []
        for a in args:
            if is_variable(a):
                if a not in mapping:
                    mapping[a] = f"{a}_{idx}"
                new_args.append(mapping[a])
            else:
                new_args.append(a)
        return format_atom(pred, new_args)

    return [rename(p) for p in premises], rename(conclusion)

def match_premises(premises, facts, theta):
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for fact in facts:
        new_theta = unify(first, fact, theta.copy())
        if new_theta is not None:
            yield from match_premises(rest, facts, new_theta)

def fol_fc_ask(facts, rules, alpha):
    kb = set(facts)
    while True:
        new = set()
        for rule in rules:
            premises, conclusion = standardize_variables(rule)
            for theta in match_premises(premises, kb, {}):
                q_prime = substitute(theta, conclusion)
                if q_prime not in kb and q_prime not in new:
                    new.add(q_prime)
                    phi = unify(q_prime, alpha, {})
                    if phi is not None:
                        return True, phi, kb | new
        if not new:
            return False, None, kb
        kb.update(new)

initial_facts = [
    "American(Robert)",
    "Enemy(A, America)",
    "Owns(A, T1)",
    "Missile(T1)"
]

rules = [
    (["Missile(x)"], "Weapon(x)"),
    (["Missile(x)", "Owns(A, x)"], "Sells(Robert, x, A)"),
    (["Enemy(x, America)"], "Hostile(x)"),
    (["American(p)", "Weapon(q)", "Sells(p, q, r)", "Hostile(r)"], "Criminal(p)")
]

query = "Criminal(Robert)"

proved, substitution, final_kb = fol_fc_ask(initial_facts, rules, query)

print("Query:", query)
print("Proved:", proved)
print("Substitution:", substitution)
print("Derived Facts in KB:")
for fact in sorted(final_kb):
    print(" -", fact)

