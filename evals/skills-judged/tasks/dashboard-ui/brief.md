Build the main screen of **Fieldnote**, an internal dashboard a plumbing company's dispatcher keeps open all day.

The dispatcher needs to see at a glance:
- today's numbers: 23 jobs scheduled, 14 completed, 3 running late, 2 unassigned;
- a list of today's jobs (at least 8 rows) with time window, customer, address, job type, assigned technician and status (Scheduled, En route, On site, Done, Late, Unassigned);
- which technicians are free right now (6 technicians, 2 free);
- the two unassigned jobs, prominently, with an obvious way to assign them.

Use realistic sample data. Late and unassigned work must be impossible to miss without the screen shouting. It is used on a 1440 px desktop monitor most of the time and occasionally on a 390 px phone in the van.

Deliver one self-contained file, `index.html`, with inline CSS and (if needed) inline JavaScript. No frameworks, no build step, no external images; Google Fonts via `<link>` is allowed.
