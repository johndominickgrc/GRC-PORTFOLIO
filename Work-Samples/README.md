# John Dominick III | Security engineering and GRC

I assess what a security control is supposed to do, what the evidence supports, and what still needs to be tested. These examples draw on my cyber range internship and healthcare capstone.

**Reading guide.** Each section identifies my contribution. The review tables, validation steps and sample records are new illustrations. They contain no original tickets, logs, screenshots or scan exports.

## 1. Amazon Linux 2023 | DISA STIG remediation

I assessed and remediated findings covering password security, file integrity monitoring, protection of audit tools and firewall configuration. I also reviewed OpenSCAP results produced by a teammate.

### How I would validate a remediation

| Area | Evidence to examine | Decision |
|---|---|---|
| Password policy | Effective settings for the affected account types | Check whether the policy covers existing accounts as well as new ones. |
| File integrity | AIDE baseline, scheduled checks and latest report | Installation alone leaves monitoring unverified. Look for a recent completed check and review of changes. |
| Audit tools | Ownership and permissions for the tools in scope | Compare each tool with the applicable STIG requirement and flag exceptions individually. |
| Firewall | Configured backend, running service and active policy | A setting such as `FirewallBackend=nftables` describes the selected backend. Confirm the rules actually in effect before closing the finding. |

**Sample review note.** The configuration matches the expected backend. The evidence package lacks the active policy. Keep the finding open and request runtime evidence plus a repeat assessment of the affected rule.

## 2. OpenSCAP | Interpreting a rescan

My role was to review results and identify outstanding findings. A teammate ran the scans. I would reconcile the system scope, profile version and rule identifiers before reporting a change in posture.

**Illustrative comparison using fictional counts**

| Review | Pass | Fail | Error | Checks attempted |
|---|---:|---:|---:|---:|
| Initial | 16 | 4 | 0 | 20 |
| Follow-up | 15 | 2 | 3 | 20 |

The number of failures fell from four to two. Three checks returned errors, so the totals alone cannot establish that two findings were fixed. I would compare the individual rule results, resolve the assessment errors and request a rerun. A previous failure that now returns an error remains unresolved.

## 3. SentinelOne and Splunk | Detection coverage

I investigated API connectivity and event ingestion to determine what endpoint information reached Splunk. The key question was whether an analyst could see a security event from the endpoint.

| Illustrative observation | What it supports | Next check |
|---|---|---|
| Current device inventory appears | The inventory feed is working for the sampled device | Check the separate security event feed. |
| The source records a test event | The endpoint platform captured the event | Match its timestamp and identifier in Splunk. |
| The event appears in Splunk | Delivery worked for that event | Confirm the intended alert reached the analyst. |

**Assessment decision.** Inventory alone cannot establish detection coverage. For a missing event I would record the last confirmed stage, check the collection window and request an authorized repeat test. I would report ingestion and alert delivery separately.

## 4. AWS Lightsail | Inventory and log coverage

I supported server inventory and log coverage reviews. My approach is to start with the expected systems and reconcile them against observed sources. Starting with a list of active senders can leave silent systems out of the review.

**Fictional inventory excerpt**

| Asset | Expected source | Observation | Follow-up |
|---|---|---|---|
| lab-a | Operating system logs | Recent events within the review window | Check required event categories. |
| lab-b | Operating system logs | No matching source | Reconcile host aliases and confirm forwarding status. |
| lab-c | Endpoint events | Agent check-in only | Verify event ingestion separately. |

For this example, only lab-a has evidence of recent operating system logs. I would report the other two observations separately because the missing evidence differs.

## 5. Backup assurance | Recovery planning

I reviewed snapshot evidence and supported recovery planning. I could verify the existence of snapshots. Restore testing remained pending, so I could not verify recovery time or service readiness.

**Proposed test record**

1. Identify the approved recovery target and maximum acceptable data loss.
2. Confirm ownership, authorization, cost and an isolated test destination.
3. Record the snapshot timestamp and the start of the recovery exercise.
4. Have the service owner validate data freshness and required functions.
5. Record elapsed time, compare it with the target and document exceptions.

**Decision for leadership.** Approve a timed restore exercise before relying on a recovery estimate. Keep the recovery finding open until the service owner confirms the result.

## 6. Security maturity | From evidence to closure

I built a maturity scorecard and an evidence register, tracked remediation gaps, and wrote a seven-step closure guide for engineers. I co-led server security work and coordinated follow-up across teams.

**Reconstructed workflow**

1. Define the practice, scope and expected outcome.
2. Match available evidence to the requirement.
3. Record the gap and distinguish a failed check from missing evidence.
4. Assign an owner and agree on a corrective action.
5. Document the change and collect dated evidence.
6. Validate the result against the original requirement.
7. Record the decision, reviewer and any remaining risk.

**Example of a closure decision.** A current backup policy shows that a procedure exists. A successful exercise record shows that the team tested recovery. I would track those as separate claims so completion of the policy cannot close the recovery test.

## 7. Okta | Identity and access management evaluation

I led vendor discovery, coordinated a technical demonstration and wrote the recommendation report that informed the academy’s adoption decision. My contribution covered evaluation and recommendation.

**Illustrative vendor review questions**

| Decision area | Question | Evidence to request |
|---|---|---|
| Access lifecycle | What happens to application access when a user leaves? | Demonstration with a test account and an audit record |
| MFA | How are exceptions approved and reviewed? | Sample policy and exception review |
| Operations | Can an analyst trace a failed sign-in to a policy decision? | Example event and field definitions |

I would distinguish capabilities demonstrated in a vendor session from controls verified in the organization’s own environment.

## 8. Akira ransomware | Healthcare risk briefing

For a simulated hospital, I assessed how compromised remote access could lead to loss of clinical system availability. I applied NIST SP 800-30 and presented the findings to leadership. On the capstone scale, **likely** occurrence and **severe** impact produced a **Critical** rating.

| MITRE ATT&CK technique | Risk to the hospital | Recommended assurance check |
|---|---|---|
| T1133 · External Remote Services | Unauthorized access through a remote session | Verify MFA coverage across VPN accounts and review exceptions. |
| T1003.001 · LSASS Memory | Compromised credentials could expose additional systems | Verify endpoint protection and alert review on clinical support systems. |
| T1562.001 · Impair Defenses | Analysts could lose visibility into affected endpoints | Validate tamper protection and missed check-in alerts. |
| T1486 · Data Encrypted for Impact | Staff could lose timely access to patient records | Test recovery from immutable backups with clinical service owners. |

**Leadership recommendation.** Prioritize remote access protection, endpoint visibility and timed recovery. For each decision, name the person who will verify the control and the evidence they will bring back.

[Connect on LinkedIn](https://www.linkedin.com/in/johndominickcybersec)

[Sample evidence register](evidence-register.csv) · [Sample corrective action plan](corrective-actions.csv)
