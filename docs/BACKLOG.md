# Backlog — explicitly out of scope for v1

Listed here so these don't creep into v1 scope mid-implementation or
mid-review. Revisit post-launch.

- **Payments** — no online payment processing; v1 booking has no money
  changing hands through the platform.
- **Messaging** — no in-app chat between students and tutors.
- **Video calls** — no built-in video/conferencing integration.
- **Notifications** — no email/SMS/push notifications for booking events.
- **Admin dashboard** — no internal tooling for moderating users, tutors,
  or bookings.
- **Mobile app** — web only.
- **Reviews / ratings** — no tutor rating or review system.
- **Calendar sync** — no Google Calendar / iCal export or two-way sync.
- **Multi-timezone support** — the app assumes a single timezone for all
  users. `timestamptz` is used throughout the schema so this can be added
  later without a data migration, but no timezone conversion, display, or
  per-user timezone preference is implemented in v1.
