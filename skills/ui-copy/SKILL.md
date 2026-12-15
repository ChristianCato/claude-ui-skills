---
name: ui-copy
description: Review and rewrite the words in any website, app, dashboard or tool built with Claude so they read as written by a thoughtful person, not generated. Covers headlines, buttons and CTAs, forms, errors, empty states, confirmations, navigation, landing pages and AI-sounding phrasing. Use when asked to review, polish or rewrite copy, microcopy or UX writing, alongside ui-polish for a full review, or as baseline writing rules when building a new page.
---

# UI copy

Words are interface. Every line should help someone do something or decide something. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Reviewing an existing page or app:**
1. Read every user-facing string: headings, buttons, labels, placeholders, tooltips, errors, toasts, empty states, alt text, page titles, meta descriptions.
2. Go through the sections below in order. Note every violation with the file/line and the rewrite.
3. Apply the rewrites. Keep meaning and any legal or required wording intact.
4. Report back in a short list grouped by section: before → after, one line each. Flag anything you deliberately left alone.

**Building something new:** treat every section as the baseline spec for all copy.

Match the existing language variant (British or American English) and stay consistent with it.

---

## 1. Remove the AI tells (do this first)

- **Hype words:** cut "seamless", "effortless", "revolutionary", "cutting-edge", "game-changing", "unlock", "unleash", "elevate", "empower", "supercharge", "next-level", "robust", "leverage", "harness", "delve", "journey", "landscape", "realm", "tapestry".
- **Empty openers:** delete "Welcome to…", "In today's fast-paced world…", "Introducing…", "Look no further".
- **Rule of three padding:** "Fast, simple, and powerful." If all three aren't proven on the page, keep the one that is.
- **"Not just X, it's Y"** and "It's not about X, it's about Y" constructions: say Y.
- **Em dashes everywhere:** use full stops, commas or colons instead. One em dash on a page at most.
- **Emoji as bullet points or decoration** in headings and lists: remove.
- **Vague claims:** replace "boost your productivity" with the specific outcome ("Send invoices in two clicks").
- **Redundant eyebrows and taglines** that repeat the headline: delete.
- **Fake social proof** ("Trusted by thousands", "Join 10,000+ users") with no real number behind it: remove or replace with something true.
- **Over-friendly filler:** "Oops!", "Uh-oh!", "Woohoo!", "Let's get started on this exciting journey!" Calm beats cute.
- **Rhythm tells:** balanced couplets ("We build the tools. You build the future."), caption fragments ("Five tools, three teams."), aphorisms, and every sentence the same length. Write plain statements and vary the length.
- **Setup then payoff:** "Here's the thing:", "The result: 40% faster". Say the thing.
- **Bow-tie endings:** a closing line that sums up the section. Stop on the last real point.
- **Placeholder people and data in shipped copy:** "Acme", "John Doe", "Lorem ipsum", round made-up numbers. Use the project's real names, products and figures, or ask for them.
- **Greeting headlines in apps** (`Welcome back, Damir! 👋`): the title names the context instead (the page, or "October 2026"). Placeholders are short: `Search`, not `Search anything...`.
- **The echo:** the same price, date or count printed in four or more sections. Say it once, where it does work.
- **Swap test:** if a headline would work on a competitor's page, rewrite it around a noun only this product has.

## 2. Principles

- **Clear over clever.** If a pun needs a second read, it costs the user time.
- **Specific over general.** Numbers, names and outcomes beat adjectives.
- **Short over long.** Cut every word that doesn't change the meaning. Then cut again.
- **Front-load the point.** The first two or three words of any line should carry the meaning; people scan.
- **One idea per sentence. One job per screen.**
- **Plain words.** "Use" not "utilise", "help" not "facilitate", "start" not "commence", "buy" not "purchase" (unless it's the domain term).
- **Active voice.** "We couldn't save your file", not "Your file could not be saved".
- **Talk to the user as "you".** Use "we" for the product/company, sparingly. Don't mix "my" and "your" for the same thing ("My account" vs "Your account": pick one).
- **Same thing, same word.** If it's a "project" on one screen, it's not a "workspace" on the next. Keep a mini glossary if needed.
- **Reading level:** aim for what a 12–14 year old reads easily. Short sentences, common words.

## 3. Headlines and structure

- **Headline says what it is or what you get**, not how great it is. "Track every invoice in one place" beats "The future of finance".
- **Subheading explains how or for whom** in one sentence. No second slogan.
- **Sentence case** for headings, buttons, labels and menus. Not Title Case.
- **No full stops** in headings, buttons, labels or single-line list items. Use them in body sentences.
- **Scannable sections:** headings that make sense read on their own, so someone skimming only headings still gets the story.
- **Lead with the benefit, follow with the feature.** "Get paid faster. Automatic reminders chase late invoices."
- **Word budget:** about 80 words per 900px-tall screen at 1440 (labels count) and ~450 visible words per landing page. Hero: headline ≤7 words, one sentence ≤12 words, one or two actions. Section heads ≤6 words.
- **Section heads say what the visitor will see** ("Three loaves a morning"), never a category ("Features", "Our story", "Why us").

## 4. Buttons and CTAs

- **Verb + object.** Say what happens: "Create account", "Send invoice", "Download report". Never "Submit", "OK", "Click here" or "Learn more" on its own.
- **The button matches the heading.** A dialog titled "Delete project?" has a button "Delete project", not "Yes".
- **One primary CTA per view.** Secondary actions read as secondary ("Not now", "Cancel").
- **Destructive buttons name the thing destroyed.** "Delete 3 files", not "Confirm".
- **Two to four words.** If it needs more, the heading isn't doing its job.
- **Landing page CTA:** first-person or outcome-led often wins ("Start my free trial", "Get my report"). Add a short reassurance line under it if friction exists ("No card required", "Cancel any time").
- **Links describe their destination.** "See pricing", not "here".

## 5. Forms

- **Labels above fields, always visible.** Placeholders are for examples only ("e.g. jane@company.com"), never the label.
- **Ask only for what you need.** Every field must earn its place. Mark the rare optional field "(optional)" rather than starring every required one.
- **Helper text before the error, not after.** Put format rules ("At least 8 characters") under the field up front.
- **Explain why you need sensitive data.** "We'll only use your phone number for sign-in codes."
- **Field names people use.** "Name on card", not "Cardholder designation".

## 6. Errors, warnings and validation

- **Say what happened and how to fix it**, in that order. "That email's already registered. Sign in instead?"
- **Never blame the user.** Not "You entered an invalid date"; say "Enter a date in the format DD/MM/YYYY".
- **No codes or jargon on their own.** "Error 500" means nothing; "Something went wrong on our side. Try again in a minute." (keep the code small for support if useful).
- **No "Oops".** Calm, plain and helpful. The worse the problem, the plainer the words.
- **Inline, next to the problem**, not only in a banner at the top.
- **Warnings before damage, not after.** "This will remove access for 12 people."

## 7. Confirmations and feedback

- **Confirm the specific outcome.** "Invoice sent to Acme Ltd", not "Success!".
- **Offer the next step or undo.** "Project archived. Undo".
- **Confirmation dialogs ask a real question** with the consequence: "Delete 'Q3 report'? This can't be undone."
- **Loading text says what's happening** if it takes more than a second or two: "Importing 240 contacts…".
- **Never fake success.** A form with no endpoint says "Nothing was sent: this form isn't connected yet". A missing fact becomes a visible muted blank ("Venue to be announced"), at most two per page, listed in the handoff. Missing links point to a real section, never an invented route.
- **No toast for an effect the user can already see.** Toasts are for failures and invisible effects.

## 8. Empty states and onboarding

- **Every empty state: what goes here, why it's useful, and a CTA to fill it.** "No invoices yet. Create your first one to start getting paid." [Create invoice]
- **First-run screens explain one thing at a time.** No walls of feature tours.
- **Search with no results** suggests a next move: check spelling, broaden filters, or create the thing.

## 9. Navigation, labels and small text

- **Nav labels are nouns people expect:** "Pricing", "Docs", "Account". No clever names.
- **Tooltips add information**, they don't repeat the label.
- **Numbers:** use numerals ("3 files", not "three files"), consistent date/time formats, units and currency symbols.
- **Plurals handled properly:** "1 file" / "2 files", never "1 file(s)".
- **Truncation-proof:** key words first so truncated text still makes sense.
- **Alt text describes purpose**, not "image of". Decorative images get empty alt.
- **Page titles and meta descriptions** are specific and unique per page.

## 10. Tone

- **Match the moment.** Neutral for routine actions, warmer for success, plain and serious for errors, money, security and deletion.
- **Confident, not loud.** No exclamation marks except for genuine celebration (and rarely then).
- **Human, not chummy.** Write like a helpful colleague, not a mascot.
- **Consistent voice across the whole product.** If one screen jokes and the next is legalese, it reads as stitched together.

---

## Review output format

```
## UI copy review: <page/component>

### Rewritten
- [Buttons] "Submit" → "Create account" (SignupForm.tsx:58)
- [AI tells] "Unlock seamless productivity" → "Send invoices in two clicks" (Hero.tsx:12)
...

### Left as is (with reason)
- Footer legal text: required wording.

### Worth considering
- One or two bigger changes that need the owner's call (e.g. naming, positioning).
```

---
Some rules adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0, changes made) and [Hallmark](https://github.com/Nutlope/hallmark) by Nutlope (MIT).
