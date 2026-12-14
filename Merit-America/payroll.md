# Payroll | Privileged access review

**Question.** Could a reviewer establish who changed payroll settings and whether someone approved the change?

In this exercise I identified two weaknesses. Broad administrative rights allowed one account to change payroll settings without independent oversight. A generic administrator identity made it difficult to attribute the action to an individual. The account name alone cannot identify the person responsible.

| Recommendation | Proposed validation |
|---|---|
| Replace shared administrative access with named accounts | Match a sampled change to a unique identity and current employee record. |
| Restrict payroll permissions by role | Compare assigned rights with job duties and check that changes require independent approval. |
| Require MFA for administrators | Review enforcement settings and a sampled authentication record. |
| Verify offboarding | Compare departure times with account revocation and review any later activity. |

**Decision.** Prioritize individual accountability and role review together. Even a strongly authenticated account can retain permissions its owner no longer needs.

[Back to projects](README.md)
