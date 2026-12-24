# UX: thinking, structure and flows

Sources to go further: [Nielsen's ten heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [Laws of UX](https://lawsofux.com).

## Useful laws

| Law | In practice |
|---|---|
| Hick | More choices, and more complex ones, take longer. Reduce, group or recommend |
| Fitts | Make frequent targets large and close; separate dangerous ones |
| Jakob | People expect your product to work like those they know. Innovate where it brings value |
| Miller | Working memory is limited. Chunk information; do not use "7 items" as a menu rule |
| Tesler | Some complexity cannot be removed. Let the system carry it rather than the user |
| Postel | Accept varied input formats, return a clean one |
| Von Restorff | The different element is remembered. Use it once |
| Serial position | First and last items are better remembered |
| Peak-end | Take care of the hardest moment and the ending |
| Goal gradient | Motivation rises near the goal. Show real progress |
| Zeigarnik | Unfinished tasks stay in mind. Allow saving and resuming |
| Aesthetic-usability | Beauty makes people more tolerant and can hide problems in tests |
| Doherty | Keep the exchange fast; around 400 ms is the classic target |

These are tendencies, not guarantees. Observing five real users beats quoting a law.

## Usability check

Based on Nielsen's heuristics:

1. The system shows what is happening.
2. It speaks the user's language.
3. People can go back, cancel and undo.
4. The same thing looks and behaves the same way.
5. Errors are prevented before being explained.
6. Options are visible; nothing has to be memorized.
7. Beginners are guided, experts have shortcuts.
8. Each screen contains only what helps.
9. Error messages say what happened and how to fix it.
10. Help is easy to find, short and tied to the task.

## Perceived affordance (Norman)

- What can be acted on must look like it. What cannot must not.
- Every action has immediate feedback.
- Place a control near what it changes.
- Use constraints to make mistakes impossible rather than forbidden.

## Response time

| Delay | Response |
|---|---|
| About 0.1 s | Feels instantaneous; no loader |
| About 1 s | Flow is kept; a light state is enough |
| More than 1 s | Show activity, or a skeleton faithful to the content |
| About 10 s and more | Real progress, possibility to leave or cancel |

Use optimistic updates only if the failure can be undone cleanly.

## Information architecture

- Organize by users' tasks and vocabulary, not by the company's departments.
- Each label announces what is behind it. Test with a card sort or tree test when stakes are high.
- Prefer a clear structure to a "three clicks" rule: each step must bring confidence.
- Always answer: where am I, what can I do, how do I go back?
- Use progressive disclosure: the essentials first, details on demand.

## Flows

- Write the flow before the screens: entry, steps, decisions, errors, exit.
- Ask only for what is needed now, and explain why for sensitive data.
- Let people try or understand before creating an account, when possible.
- Reserve confirmation for serious or irreversible actions; prefer undo elsewhere.
- Deal with: first visit, return visit, no result, no network, expired session, no permission, very long content.

## Honest persuasion

- Never: fake urgency or scarcity, prechecked consent, hidden costs, guilt-tripping refusal, a cancellation harder than sign-up, ads disguised as content.
- Show the total price early, and give accept and refuse equal ease.
- Use only real, verifiable proof.
