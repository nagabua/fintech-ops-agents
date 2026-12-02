# Time-to-Yes: AI agents for community bank onboarding

## The problem

Community and mid-tier banks run on deposits. They take in low-cost money from checking and savings accounts and lend it out at higher rates. That spread is how they make money.

That model is under pressure. Neobanks and big banks are winning the new checking accounts, and deposits got more expensive when interest rates went up. Every new customer matters more than it used to.

But online account opening leaks customers in two places. Some applicants give up halfway through the form. Others finish, get flagged by an identity check, and sit in a manual review queue for days. At more than a quarter of banks and credit unions, over half of online applications are abandoned (Jack Henry).

Picture Maria. She applies Monday night, misses one of the "which of these addresses have you lived at?" questions, and lands in the review queue. By Wednesday nobody has contacted her, so she opens a Chime account in five minutes. The bank never knew how close it came.

Banks talk about competing on relationships and service. In practice, their onboarding is built to control cost and risk, and customers feel that as silence and waiting.

In 2026, speed is part of service. A bank that can't say yes quickly online will keep losing deposits to one that can.

## Why I'm building this

I spent 10+ years building a digital account opening platform used by more than 250 community and mid-tier banks, including names like Santander and Bank of the West.

We made the front end fast. Applicants could verify their identity, answer a few questions, and fund their account with Plaid, Apple Pay or Google Pay in minutes.

But behind that front end, one thing never changed: when an application was flagged, a person had to review it by hand. They pulled up the identity results, the application, the bank's policy, and decided what to do. On average, 15% of applications sat in the review queue for about 2–3 days.

Every bank I worked with had this bottleneck. Big or small, east coast or west coast, the review queue was where good customers waited, and where some of them gave up.

At the time, there wasn't a good way to fix it without hiring more people. That's changed. AI agents can now gather the context, explain what went wrong, and draft the next step in seconds, while a person still makes the decision.

So I'm building that, in public, one agent at a time, and sharing the code, the decisions, and what I learn along the way.

## Who it's for

This is for community and mid-tier banks and credit unions: institutions with lean teams that compete with neobanks and big banks for every new account.

Inside the bank, it's for three groups:

- **Reviewers:** the analysts working the exception queue. The agent gathers the context and drafts a recommendation, so they spend their time on judgment, not digging through screens.
- **Banking officers:** the people customers actually talk to. They get a clear, plain-English summary of where an application stands and what's needed from the customer.
- **Admins and ops leads:** the people who own the bank's rules and the queue. They set the policies the agent follows, and see how quickly applications move.

And for the people who care about the outcome:

- **Compliance and BSA officers:** the agent never approves or declines anyone, never clears a sanctions match, and shows its reasoning for every case.
- **Retail and digital banking leaders:** fewer good applicants lost in the queue means more funded accounts and more deposits.

The code is open source, so developers at banks, fintechs and account opening platforms can also use it as a starting point.

## The landscape

AI for bank onboarding isn't new, and that's a good sign: it means the problem is real. Here's who's working on it today.

- **Account opening platforms** are adding AI to their own products. Narmi, for example, launched an AI assistant for account opening reviews and reports cutting decision time on its slowest applications by 83%. These tools work well, but only for banks already on that platform.
- **KYC and compliance vendors** like Alloy are adding AI agents that read screening results and help analysts work through alerts. Their focus is compliance teams and their own data.
- **Consultancies and cloud providers** like PwC, BCG and AWS have built KYC agent systems and reference designs, mostly aimed at large banks and big transformation projects.
- **Agencies and platforms** focus on winning back abandoned applicants with better UX and marketing follow-up.

**What's missing:** an open, platform-independent approach built for the onboarding queue at community and mid-tier banks. Something a small ops team can understand, that shows exactly how it reasons, where the human stays in charge, and how it's tested. And something measured in deposits saved, not just analyst hours.

**That's what I'm building:** open-source agents, with the code, the guardrails, and the evals all in public, so any bank, fintech or vendor can see what a trustworthy onboarding agent looks like.

## My principles

1. **I'll build for deposits, not just efficiency.** Every agent has to help a bank keep or win customers, because deposits are how community banks make money. Saving analyst time is a bonus, not the goal.
2. **The agent recommends. A person decides.** No agent will approve or decline an application, clear a sanctions match, or contact a customer on its own, because in banking a person has to own those decisions.
3. **I'll show my work.** Every agent ships with its reasoning, its guardrails, and its test results, because a bank can't trust what it can't inspect.
4. **Open and platform-independent.** The code is open source and doesn't depend on any one vendor, because community banks run on many different platforms.
5. **Fake data only.** Everything runs on made-up applications and policies. No real customer or bank data, ever.

## What I'm building first: Time-to-Yes

*An exception review agent for community banks.*

When an online application gets flagged, Time-to-Yes goes to work right away:

1. **Gathers the case:** the application, the identity check results, any existing relationship with the bank, and the bank's own policy.
2. **Explains what happened** in plain English: "Name mismatch only. Everything else passed. Low risk."
3. **Recommends one next step** and cites the bank's policy: "Request a photo ID upload."
4. **Drafts the message to the customer**, ready for a person to review and send.

The reviewer reads it in 30 seconds and makes the call. Maria uploads her ID Monday night instead of waiting until Wednesday, and the bank keeps her deposit.

## Follow along

I'm building this in public, one agent at a time. Follow me on LinkedIn for build logs, and see the code here on GitHub.

If you work in bank operations, onboarding or compliance, I'd love to hear from you: what's the manual task you'd hand off first?
