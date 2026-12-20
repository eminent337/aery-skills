---
name: gmail-outreach-triage
description: Use when triaging Gmail threads, verifying recipients in quoted replies, drafting academic/professor/scholarship/job outreach emails, or managing @mailbot draft-only approvals.
---

# Gmail Triage & Safe Outreach Playbook (`gmail-outreach-triage`)

Safety-first workflow for inbox triage, thread replies, and high-signal academic/job outreach (used by both Aery and `@mailbot`).

## 1. Quoted-Thread Recipient Safety (Mandatory Check)
Gmail's parsed headers on quoted/forwarded threads can sometimes return the **owner's own email address** in `From:` and `To:`.
Before calling `reply` or `send`:
1. Inspect the actual message body and header chain — identify the **external correspondent's real address**.
2. Never blindly trust `gmail(action="reply", message_id=...)` when `From:` equals the owner's address.
3. Pass an explicit `to: "<real-recipient>"` (and preserve `Re: <Subject>` / `thread_id`) or verify the drafted recipient field explicitly before queueing approval.

## 2. Inbox Triage Rubric
Classify unread/active threads into three concise buckets:
1. **Urgent / Action Required:** Professors, research advisors, scholarship committees, interview invites, hard deadlines (< 7 days), critical collaborator blockers.
2. **Follow-up / Draft Ready:** Warm introductions, thank-you notes, document requests, unanswered threads > 3–5 days.
3. **Low-Priority / FYI:** Newsletters, automated receipts, marketing, resolved notifications (never trash important threads without confirmation).

Keep triage summaries compact and scannable (sender, subject, deadline/ask, recommended next step) — especially on Telegram/WhatsApp/Slack.

## 3. Draft-First & Approval-Gate Policy
- **Default to drafts:** Always use `gmail(action="draft")` or `gmail(action="reply", draft_only=true)`.
- **Never send or permanently delete** without explicit confirmation.
- Queue ready-to-send emails via:
  ```
  bot(action="queue_approval", handle="mailbot", action_type="gmail_send",
      summary="Send reply to Dr. X regarding Y",
      payload={"to": "...", "subject": "...", "body": "..."})
  ```
  and ask the user to approve with `/bot approve mailbot <id>` (or reject with `/bot reject mailbot <id>`).

## 4. Academic & Job Outreach Structure
- **Subject line:** Specific and scannable (e.g., `MSc Inquiry — InSAR Slope Stability | Peter Aryee`).
- **Paragraph 1 (1–2 lines):** Direct purpose + specific reference to their paper, lab, or posted role.
- **Paragraph 2 (2–3 lines):** Concrete matching proof (tool/method/result — e.g., Sentinel-1 SBAS, Google Earth Engine, 3D slope stability, Python/Rust/GIS).
- **Paragraph 3 (1 line):** Clear, low-friction ask (short call, confirmation, or CV review).
- **Tone:** Direct, respectful, zero fluff; run `ai-humanizer` if requested for high-stakes outreach.

## 5. Pre-Send Verification Checklist
- [ ] Recipient `to` is verified NOT to be the owner's own address.
- [ ] Subject, salutation, professor/company name, and attachment paths match the exact thread.
- [ ] Saved as a draft or queued in `/bot approvals mailbot`.
- [ ] Important contacts/deadlines persisted via `bot(action="remember", handle="mailbot", ...)`.
