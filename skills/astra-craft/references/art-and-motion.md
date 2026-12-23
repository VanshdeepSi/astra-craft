# Art and motion

## Direct the image before making it

Write one specific frame description. Include subject, viewpoint, crop, light or material, a detail that rewards attention, and space the interface actually needs. For a repair shop, try a macro photograph of a disassembled watch with the worn tooth in sharp focus, parts aligned along the reading direction and the darker bench left clear for the estimate. Use the real product where accuracy matters.

Choose the medium by the job.

| Need | Useful approach | Check |
| --- | --- | --- |
| Show scale, texture or human context | Owned or licensed photography, original image generation when available and appropriate | Credible proportions, purposeful crop, clean edges and accurate subject |
| Explain a mechanism | Authored SVG cutaway with labels in live text | Consistent projection, readable leader lines and a useful narrow view |
| Show a changing system | Canvas, native drawing or a shader driven by the same state as the controls | One input produces a legible change, also described outside the pixels |
| Let someone examine a spatial object | Actual geometry with intentional camera, lighting and materials | Silhouette at rest, plausible depth, alternate controls and a lightweight still |
| Work without external media | Original lettering, a data drawing, a print process, or a precise diagram derived from the content | Looks finished without placeholder photography or unrelated decoration |

For constructed imagery, work from silhouette to internal form to material detail. Pick a light source or print process and carry its logic through overlap, edge softness, reflection, texture and shadow. Examine the focal detail at full resolution and the whole image at thumbnail size. Make a separate art direction decision for narrow screens. Use meaningful alternative text or an equivalent accessible view. Keep decorative layers out of hit testing and the accessibility tree.

## Choreograph a change

Start with two good stills. Identify what the person is tracking. Specify the trigger, what stays fixed, what moves, the moment of control, the end state, and what happens if they reverse halfway. Choose timing after you see the distance traveled.

- **Direct manipulation.** Keep the object attached to the pointer or finger. Apply easing on release. Use pointer capture when needed, handle cancellation and offer tap or key equivalents. A slider should affect the artwork and its value readout on the same frame.
- **Feedback.** A short press or selection often reads in 80–160 ms. Show acknowledgement immediately even if the result depends on a network request. Never time a success state to a decorative animation.
- **Continuity.** A thumbnail can expand from its actual position into an inspector, keeping the same focal point. An anchored panel often needs about 180–320 ms. On close, preserve scroll, selection and focus. Redirect from the current frame on a second input.
- **Revelation.** Reveal in the logic of the material. A print can register one ink at a time. A chart can draw to its current reading while the value is already present. A scene change can follow the direction of travel. Let related elements arrive together. Try 350–700 ms for a composed entrance and shorten it on repeat visits.
- **Rest.** The stable frame deserves as much attention as the entrance. Preserve room to read. Give extended autonomous motion a pause control. Avoid flashing and scroll capture.

Treat these times as starting points. Test the middle of the motion for collisions, illegible text and accidental blank frames. Vary duration with distance, weight and input. Crossing a full screen in the time of a button press can be disorienting.

## Build the effect from the subject

Pick a technique only if its behavior helps the idea.

- **A continuous object across layouts.** Measure the old and new bounds after accounting for scroll. Render the destination layout, then animate a visual copy from the old position and scale to the new one. Keep readable text out of a nonuniform scale. Transfer focus to the real destination and remove the copy even on interruption.
- **A reveal at a material edge.** For a cutaway, use a shared coordinate for the divider, clip boundary and measurement label. Clip the top layer while keeping the two images registered. Let the user inspect an exact point by keyboard. Avoid stretching either image as the mask moves.
- **An intricate procedural print.** Define a repeatable family of curves and a seeded source of variation. Map a control to a visible property such as curvature or phase. While dragging, sample fewer paths from the same family. At rest, draw the full set. Render the export from those parameters at the requested resolution, without the controls. Check that the preview and saved result agree.
- **A physical control.** Decide the pivot, travel, stops and feedback. Rotate a dial around the real shaft. Let highlights follow the fixed light source while the index mark moves with the dial. Clamp the stored value and displayed angle together. Keep an ordinary numeric input or range available for precision.

## Implement the fallback first

Keep the final content visible by default. Add a reveal only after its prerequisites succeed. A failed image, unavailable observer or canceled timeline must leave a usable screen. For ordinary UI, prefer transforms and opacity, with clipping or masks where they provide real art direction. Animate a temporary visual layer if layout reflow would disturb the rest of the screen.

Respect the platform's reduced-motion setting, including changes while open. Replace camera travel, parallax, repeated loops and sweeping reveals with the final frame or a small local state change. Retain every result and control. Never make navigation or focus restoration depend on a transition event firing.

For live scenes, resize the backing buffer to the displayed size with a sensible pixel budget. Use elapsed time, limit jumps after suspension, stop rendering offscreen or at rest and release listeners, animation handles and GPU resources on teardown. Fall back gracefully on context loss. Measure a real interaction before adding a library or more layers.
