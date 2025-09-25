V = 20
total_tokens_neg = 14
neg_denom = total_tokens_neg + V

count_predictable_neg = 2
count_fun_neg = 0

P_predictable_neg = (count_predictable_neg + 1) / neg_denom
P_fun_neg = (count_fun_neg + 1) / neg_denom

print("Q2 Results:")
print("Denominator:", neg_denom)
print("P(predictable|-):", P_predictable_neg)
print("P(fun|-):", P_fun_neg)