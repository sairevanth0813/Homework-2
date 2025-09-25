V = 20
total_tokens_neg = 14
neg_denom = total_tokens_neg + V
prior_neg = 3/5

P_predictable_neg = (2+1)/neg_denom
P_no_neg = (0+1)/neg_denom
P_fun_neg = (0+1)/neg_denom

score_neg = prior_neg * P_predictable_neg * P_no_neg * P_fun_neg

# Example positive class (assume counts)
total_tokens_pos = 10
pos_denom = total_tokens_pos + V
prior_pos = 2/5

P_predictable_pos = (0+1)/pos_denom
P_no_pos = (1+1)/pos_denom
P_fun_pos = (2+1)/pos_denom

score_pos = prior_pos * P_predictable_pos * P_no_pos * P_fun_pos

print("Negative Score:", score_neg)
print("Positive Score:", score_pos)
print("Assigned:", "Negative" if score_neg > score_pos else "Positive")