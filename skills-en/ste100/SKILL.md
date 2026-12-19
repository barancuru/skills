---
name: ste100
description: Write or edit English technical text in the style of ASD-STE100 Simplified Technical English — UI strings, error messages, help pages, release notes, procedures, and English translations of product copy.
---
# Simplified Technical English (ASD-STE100 style)

Write English that has one meaning and reads clearly for both non-native readers and machine translation. This is a concise working summary of key STE writing rules, not the official specification (the full standard and approved dictionary are published free by ASD at `asd-ste100.org`). Apply the rules; do not claim formal STE compliance.

## Words
- Use one word for one meaning, and one meaning for each word. Keep a term list for the product and use the same term everywhere (e.g., never mix `household` and `family` for the same concept).
- Use simple, common words: `use` not `utilize`, `start` not `initiate`, `help` not `facilitate`, `show` not `display` when either fits, `about` not `approximately`.
- Use a word only in its most common part of speech.
- Avoid phrasal verbs when a single verb exists: `remove` not `take out`, `continue` not `carry on`, `examine` not `look into`.
- Avoid `-ing` forms except in fixed technical names. Write `Before you install the update` instead of `Before installing the update`.
- Keep product and technical names unchanged (`AcmeApp`, `PostgreSQL`, `QR code`).

## Sentences
- Procedural sentences (instructions): at most **20 words**. Descriptive sentences: at most **25 words**.
- One instruction per sentence. Two simultaneous actions may share a sentence.
- Start an instruction with an imperative verb: `Select the asset.` `Enter your email address.`
- Place a condition before the instruction: `If the plan is overdue, select Postpone.`
- Use active voice. Passive is acceptable only in descriptive text when the actor is unknown or unimportant.
- Use simple tenses only: present, past, future (`will`). Avoid `would`, `should`, and `might` in instructions.
- Write complete sentences with articles (`the`, `a`), except in short UI labels.

## Paragraphs and structure
- One topic per paragraph; at most six sentences.
- Write warnings as a direct command plus reason: `Do not delete the backup. You cannot restore the data without it.`
- Put procedure steps in a numbered list: one step, one action.

## UI strings
- Buttons and menu items: verb first, short (`Save plan`, `Postpone maintenance`). Reuse the same verb for the same action.
- Error messages: state what happened and what to do next: `The date is in the past. Enter a future date.`
- Leave placeholders like `{name}` or `%s` unchanged and grammatically placed.

## Final checklist
1. Every sentence is within the word limit.
2. Every term matches the product term list.
3. No phrasal verbs, unnecessary `-ing` forms, or passive voice in instructions.
4. Every instruction starts with a verb; every condition comes first.
