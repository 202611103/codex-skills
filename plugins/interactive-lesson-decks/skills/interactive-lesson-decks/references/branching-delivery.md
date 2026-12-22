# Branching PowerPoint and browser delivery

Keep scene order, choice labels, and destinations consistent. Browser backdrops can be static slide images, with animation overlaid separately. If full text accessibility or reflow is required, author a native HTML lesson rather than relying on slide-image backdrops. Keep the editable PPTX separate.

## Shared scene map

The UTF-8 JSON object has a title, size [width, height], a one-based start index, and scenes in PowerPoint slide order. Each scene has a title, image (relative local backdrop path), optional description, optional media array, and choices array. A media item has file, box, and alt. A choice has label, box, and exactly one slide (one-based scene index) or url (HTTPS). A box is [x, y, width, height] in slide units. Use unique labels per scene and keep all boxes inside the canvas. Array order becomes keyboard order. Refer to example-scene-map.json for a minimal sample.

- In PowerPoint, link the full button shape and set the link ScreenTip to its visible label, or name the linked shape "choice: <label>". Avoid duplicate links for a single button.
- For the browser, export PNG, JPEG or WebP backdrops and include original GIF or animated WebP overlays where needed. Include a meaningful static state in the backdrop so the lesson still works when reduced motion is enabled.
- From the skill folder, run: python scripts/build_player.py path/to/scene-map.json path/to/presentation.html
- Verify PowerPoint packaging with: python scripts/check_pptx.py path/to/deck.pptx path/to/scene-map.json

The standalone HTML embeds its assets. Up/Down and Left/Right move choice focus, and Enter activates it. External HTTPS links require a network connection. The PPTX checker resolves slide IDs through package relationships and compares labeled links with the scene map.

If background clicks would bypass a choice, set a suitable button-driven presentation mode. Reopen the delivered file after saving because an export may drop hyperlinks or flatten animation. Test a main path, hint and retry, and restart. In PowerPoint, test the real buttons and Tab/Enter. In a browser, test keyboard focus, Enter, and returning to a question. Use ordinary PowerPoint links and an offline companion for these controls without adding macros or global key hooks.

References: [PowerPoint action buttons](https://support.microsoft.com/en-us/powerpoint/add-commands-to-your-presentation-with-action-buttons), [PowerPoint keyboard controls](https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-deliver-powerpoint-presentations), [Ren'Py branching choices](https://www.renpy.org/doc/html/menus.html).