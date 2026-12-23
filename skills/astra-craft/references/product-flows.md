# Product flows

## Design from the outcome backward

Identify what changes, where that fact lives and how someone can tell. Follow the value through the existing component, state, route and persistence boundary. Respect the system of record. Show success only when the promised change is true. A preview should say what remains local.

For example, a shift planner needs to reassign a shift. Start with the gap in coverage, show eligible staff in context, preview the hours that would change, then update the roster and the person's total together. If another manager fills the gap first, show the updated shift and preserve the rest of the draft. This gives the interface its layout more reliably than a collection of summary cards.

## Match the working posture

- For repeated comparison, keep headers, row positions and units stable. Reserve emphasis for the differences that affect decisions. Provide a compact way to scan or filter before opening details. Keep the selected record visible when the viewport changes.
- For creation, maximize the work surface. Put frequent adjustments near their visible effect. Preserve the original, expose undo or reset where practical, and show which version will be exported.
- For a sequence, ask only what matters at that step. Preserve entered information on back and after validation. Show a review of consequential choices before committing. Put the total, unit, date or scope beside the final action.
- For native software, reuse platform menus, shortcuts, type scaling, gestures, focus behavior and accessibility APIs. For a terminal interface, check a narrow terminal, keyboard-only use, plain text without color and non-interactive output. A terminal shouldn't inherit a website hero.

## Exercise the states the work can reach

| Condition | Expected behavior |
| --- | --- |
| Initial load or refresh | Reserve the right space, distinguish waiting from an empty result, and preserve useful prior data while refreshing when safe. |
| First use or filtered empty | Offer creation or a sample on first use. For a filtered list keep the query visible and offer to clear it. |
| Pending write or rapid repeat | Block duplicate commits, keep the user's input, and handle stale responses without overwriting a newer choice. |
| Validation or network failure | Identify the field or operation, preserve the draft, explain the next step and let the user retry or exit. |
| Success | Update all affected views. Verify persistence where promised. Announce important changes without stealing focus. |
| Cancel, back or undo | Return to the right object, scroll position and input focus. Make any loss of work explicit. |

Use only the rows that apply. Consider authorization, offline behavior, time zones, long names, decimals and plural forms where they change the result. Keep displays derived from a single state so label, visual, exported file and accessible description cannot silently diverge.

## Give the work an identity

Look for the most important relationship the user currently has to calculate mentally. Turn that relationship into the distinctive interaction. A sound editor can let a selection double as the loop region and the export range. A stockroom tool can show the destination shelf at the moment of scanning. The strongest graphic in a working tool can be the explanation of a decision.

For an existing product, compare before and after with the same data. Preserve deep links, shortcuts, analytics contracts and familiar paths unless the brief calls for changing them. Verify a nearby feature that shares any component you touched.
