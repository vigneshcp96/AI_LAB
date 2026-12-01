import itertools
import pandas as pd


def implication(a, b):
  return not a or b


truth_values = [True, False]
combinations = list(itertools.product(truth_values, repeat=3))

rows = []
for P, Q, R in combinations:
  sent1 = implication(Q, P)
  sent2 = implication(P, not Q)
  sent3 = Q or R

  kb_true = sent1 and sent2 and sent3

  query_ii = R
  query_iii = implication(R, P)
  query_iv = implication(Q, R)

  rows.append({
      'P': P,
      'Q': Q,
      'R': R,
      'Q -> P': sent1,
      'P -> ~Q': sent2,
      'Q v R': sent3,
      'KB (Joint)': kb_true,
      'ii) R': query_ii,
      'iii) R -> P': query_iii,
      'iv) Q -> R': query_iv,
  })

df = pd.DataFrame(rows)
print(df.to_string(index=True))

models = df[df['KB (Joint)'] == True]
print('\nModels where KB is True:')
print(models[['P', 'Q', 'R', 'KB (Joint)']].to_string(index=True))

print('\n--- Entailment Results ---')
for query_name, col in [
    ('ii) R', 'ii) R'),
    ('iii) R -> P', 'iii) R -> P'),
    ('iv) Q -> R', 'iv) Q -> R'),
]:
  entails = models[col].all()
  print(f'Does KB entail {query_name}? {entails}')