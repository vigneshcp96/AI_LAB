from sympy import symbols
from sympy.logic.boolalg import And, Implies, to_cnf

P,Q,R = symbols("P Q R")
def convert_to_cnf(expression):
    return to_cnf(expression)

formula_input = Implies(P, And(Q, R))
cnf_result = convert_to_cnf(formula_input)

print(f"Formula: P -> (Q & R)")
print(f"CNF Representation: {cnf_result}")
for i, clause in enumerate(str(cnf_result).split("&"), 1):
    print(f"C{i}: {clause.strip().strip('()')}")