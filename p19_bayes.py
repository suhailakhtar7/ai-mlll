# Practical 19: Bayes' theorem for a diagnostic test
prior, sensitivity, specificity = 0.01, 0.95, 0.90

p_pos = sensitivity * prior + (1 - specificity) * (1 - prior)
post_pos = sensitivity * prior / p_pos
post_neg = (1 - sensitivity) * prior / (1 - p_pos)

print(f"P(Disease)              = {prior}")
print(f"P(Positive | Disease)   = {sensitivity}")
print(f"P(Positive)             = {p_pos:.4f}")
print(f"P(Disease | Positive)   = {post_pos:.4f}")
print(f"P(Disease | Negative)   = {post_neg:.4f}")
