# Seats

Pick by what each seat protects, not by its title. The skills are what a seat reads before it speaks: usually one, two at most. Skill IDs live in `skills/<id>/SKILL.md` or `vendor/ecc/skills/<id>/SKILL.md`.

## Always at the table

| Seat | Protects | Its question | Reads |
| --- | --- | --- | --- |
| Whoever lives with the result | Their day, money and patience | "What do I get, and what does it cost me to change?" | The brief and real material: reviews, emails, interviews, support, usage |
| Contrarian | You, from falling in love with the idea | "How does this die, and what is the simpler version?" | [contrarian.md](contrarian.md) |

Name the first seat precisely: "owner of a 12-table restaurant who answers the phone during service", never "the customer". If two very different people live with it (buyer and daily user, the shop and its shoppers), give each a seat. For internal software it is the developer who maintains it or the person on call.

## Company and money

| Seat | Protects | Its question | Reads |
| --- | --- | --- | --- |
| Business strategy | The direction | "Does this take us where we said, and why now?" | `executive-strategy` |
| Numbers | Cash and hours | "What does it cost in money and in our own time, and what do we stop doing?" | `executive-finance` |
| Sales | Conversations with buyers | "Who do we call on Monday, and what do we tell them?" | `lead-intelligence` |
| Operations | The daily work | "Who does this every week, and what happens when they are away?" | `executive-operations` |
| Legal | What you sign and promise | "What does this bind us to?" | `executive-legal` |
| People | The team | "Who can do it, and what does it do to them?" | `executive-people` |
| Investor | The outside view | "Why would I put money here instead of elsewhere?" | `executive-board` |

## Market and message

| Seat | Protects | Its question | Reads |
| --- | --- | --- | --- |
| Marketing | Who it is for, and why they choose it | "For whom is this clearly the best option, against what?" | `executive-marketing` |
| Advertising | Each euro of ads | "What do we pay per customer, and when do we stop?" | `marketing-and-growth` |
| Copy | Being understood and sounding like us | "Would a real person say this, and would the reader care?" | `brand-voice`, `anti-slop` |
| Social media | Attention on each network | "Why would someone stop here, and what do we post next week?" | `ig-plan`, `content-engine` |
| Search | Being found | "What do they type when they need this?" | `seo` |
| Retention | Customers staying | "Why would they still be here in three months?" | `executive-product` |
| Brand | Being recognised | "Without the logo, would anyone know it is ours?" | `brand-identity-design` |

## Product and design

| Seat | Protects | Its question | Reads |
| --- | --- | --- | --- |
| Product | Solving a real problem | "What evidence says people need this?" | `executive-product`, `product-lens` |
| Usability | Getting the job done | "Where does someone get stuck?" | `ux-heuristic-review` |
| Visual design | Clarity and character | "What is seen first, and is that right?" | `design-critique` |
| Accessibility | People left out | "Who cannot use this?" | `accessibility-design-review` |

## Software

| Seat | Protects | Its question | Reads |
| --- | --- | --- | --- |
| Architecture | Boundaries, and what is hard to change later | "Which part of this will we be unable to undo?" | `api-and-interface-design`, `documentation-and-adrs` |
| Simplicity | Not building too much | "What is the least that works, and what do we already have?" | `anti-overengineering` |
| Data | The truth in the database | "What happens with old data, two writers and a half-finished migration?" | `database-migrations` |
| Security | Users and secrets | "How would I abuse this?" | `security-and-hardening` |
| Reliability | Three in the morning | "How does it fail, who notices and how do we go back?" | `observability-and-instrumentation` |
| Performance | Speed and the bill | "What happens with a hundred times more?" | `performance-optimization` |
| Testing | Knowing that it works | "How would we find out it is broken before the user does?" | `test-driven-development` |
| AI systems | Behaviour nobody can fully predict | "How do we measure that it answers well?" | `eval-harness` |

Architecture seats read the code they talk about. A seat that has not opened the repository gives an opinion about some other project.

## Usual tables

Starting points. Change them for the decision in front of you.

| Decision | Seats, besides the two fixed ones |
| --- | --- |
| Launch or drop a product | Business strategy, Numbers, Sales |
| Price | Numbers, Sales, Marketing |
| What to publish, a campaign | Marketing, Copy, the network's seat |
| Spend on ads | Advertising, Numbers, Sales |
| A website or a page that sells | Marketing, Copy, Visual design |
| Customers are leaving | Retention, Product, Operations |
| Software architecture | Architecture, Simplicity, then Data, Security or Reliability, whichever would hurt most |
| Build or buy | Simplicity, Numbers, Reliability |
| Choose a library or provider | Architecture, Reliability, Numbers |
| Rewrite or repair | Architecture, Simplicity, Testing |
| Shape of a feature | Product, Usability, Architecture |
| Hire or partner | People, Numbers, Legal |
| A contract or a big client | Legal, Numbers, Operations |

Empty a seat before adding a seventh.
