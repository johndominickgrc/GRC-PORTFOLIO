# Technical evidence | Four coursework examples

## SQL review

I filtered login records by time, outcome, date and location, then used department and office filters to identify employee groups for follow-up. The [SQLite example](login-review.sql) isolates failures strictly after 6 p.m. The boundary matters. A failure at exactly 6 p.m. is excluded, as is a successful login at 7:30 p.m. Only event 2 qualifies.

**Decision.** Treat a match as a review candidate. Check time zone, shift assignment and related activity before escalating it.

## Linux permissions

I used `ls -la` to inspect the research team’s files, including hidden files. I changed owner and group permissions on an archived file to read-only and removed group traversal from the drafts directory. I checked the directory afterward with `ls -ld drafts`.

**Review point.** The command `chmod g-x drafts` removes group traversal. To support an owner-only conclusion, also inspect other permission bits and any access control lists. Removing one permission alone cannot establish the full access state.

## Python access review

I wrote an exercise that read an IP allow list, removed revoked entries and wrote back the updated list. The original exercise assumed unique entries. In the [reconstructed example](access-review.py), I filter all occurrences and leave the source file untouched. The test covers duplicate entries, an absent address and a repeated run.

**Decision.** Compare proposed removals with the approved request before applying a change. A correct script cannot establish whether a removal was authorized.

## DNS incident

I reviewed a training capture from a failed website request. A DNS query over UDP was followed by an ICMP destination-unreachable response indicating that UDP port 53 was unreachable. The browser could not resolve the site name through that request.

**Decision.** Investigate the resolver and network policy before assigning a root cause. Verify that the service is listening and compare a fresh lookup with the original trace. The error alone does not establish a malicious action or a website outage.

[Back to projects](README.md)
