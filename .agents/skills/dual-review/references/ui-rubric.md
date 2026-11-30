# UI review rubric

Paste this into the UI-mode prompt, after the one-line context, the widths, themes and states to reach. Reviewers start with no context, so they cannot open this file themselves. Fill in step 5 before pasting.

Answer in this order:

1. First look, before judging: what is this screen, what is the primary thing on it, and what would you click first? Then do the main task the screen is for, and say where you hesitated or got lost. A wrong answer or a lost step is a UX finding, the most important kind.
2. Walk that task again as two personas, a first-time user and a hurried expert (plus any the prompt names), and say where each stalls. At each decision point count the visible choices (more than four is a finding) and note anything the user must remember from one step to the next.
3. Score Nielsen's ten heuristics 0–4, or n/a where one does not apply, each with its key issue: visibility of system status, match with the real world, user control and freedom, consistency and standards, error prevention, recognition rather than recall, flexibility and efficiency, aesthetic and minimalist design, help recognizing and recovering from errors, help and documentation.
4. Defects, each with its screenshot and region: hierarchy (what competes with the primary thing), spacing and alignment that differ between like elements, type and color that differ from the rest, contrast and readability, states that look broken or missing, keyboard focus you cannot see or follow, touch targets too small, text that is cut off or overflows at any width, console errors, filler copy.
5. Generated-UI tells: <paste the list under "Tells of generated UI" from the `frontend` skill here>.
6. Against the references, if any: what they do better, concretely ("the reference keeps one accent; here three colors compete").
7. A score out of 10 for hierarchy, consistency, polish and match to references. Scores, heuristic ones included, are for comparing rounds, not for stopping.
