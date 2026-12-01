# How an agent verifies and fills the data, with the owner's consent

An agent (Claude or any other) may help a unit owner keep their Cyber Essentials data current. It works only inside the owner's own fork or vault, and only under a consent record the owner wrote.

## The consent record

A file in the owner's fork, `data/consent/<id>.json`:

```json
{
  "id": "consent-hl-001",
  "granted_by_role": "Operations manager (IT lead)",
  "unit": "harbour-lane/it-platform",
  "agent": "the agent's name and session link",
  "may_read": ["device management update report (export only)"],
  "may_write": ["data/units/harbour-lane__it-platform.json: controls.security-update-management.evidence"],
  "may_not": ["change any setting in a live system", "send data outside the fork", "mark a control met without the owner's review"],
  "valid_from": "2026-11-01",
  "valid_until": "2027-02-01",
  "revoked": false
}
```

## The rules

1. No consent record, no access. The record names the unit, what may be read, what may be written, and an end date.
2. Read-only on live systems. An agent reads exports the owner gives it, or uses read-only API scopes the owner set up. It never changes a firewall, a policy or an account.
3. It writes findings and evidence entries, each with `verified_by: "agent-with-consent"` and the `consent_ref`. `tools/ce.py validate` fails any agent-verified evidence with no consent_ref.
4. It may propose a status change (for example `partial` to `met`) as a commit or pull request in the owner's fork. The owner merges it. The agent never merges its own change.
5. It never reports a pass. It reports which requirement a piece of evidence points at and what is still unanswered. Only a certification body certifies.
6. Every agent commit carries `Agent:` and `Claude-Session:` trailers, so the owner can see who wrote what.
7. Nothing from the fork goes to this public repository, to us, or to any service the record does not name.
