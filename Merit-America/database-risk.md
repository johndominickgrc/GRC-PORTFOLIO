# E-commerce database | Risk assessment

**April–June 2025 exercise · NIST SP 800-30 Rev. 1 informed assessment**

I assessed a fictional internet-accessible MySQL database used by employees for sales leads and marketing. The business needed remote access. The central question was whether that need justified unrestricted network exposure.

I used the exercise’s three-point scales and multiplied likelihood by severity. All three scenarios received severity 3. Likelihood therefore drove the ranking. The scores are relative priorities, not probabilities or a scoring formula prescribed by NIST.

| Event | Calculation | Rationale |
|---|---|---|
| External disclosure | 3 × 3 = 9 | Broad reachability increased the opportunity for unauthorized access. |
| Accidental staff deletion | 2 × 3 = 6 | A mistake by a user with write privileges could disrupt business operations. |
| Unauthorized customer change | 1 × 3 = 3 | The scenario provided less support for a customer having a path to modify records. |

**Recommendation.** Restrict database access to approved network paths, require strong authentication, scope permissions by role and verify encrypted connections. Preserve access for authorized staff. Test recovery separately because restricting network access cannot prevent every accidental deletion.

**Reassessment.** Before lowering the top score, request a reviewed access policy, evidence that unauthorized connections are denied and confirmation that authorized employees can still perform required work. Residual risk remains unscored pending validation.

[Risk register](risk-register.csv) · [Back to projects](README.md)
