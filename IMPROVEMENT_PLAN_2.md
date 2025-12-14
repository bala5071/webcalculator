# Improvement Plan - Iteration 2

## Executive Summary
We will enhance the UI/UX to more closely resemble the familiar Windows Calculator layout and interaction model so end users find the app easier to use. Changes include a keypad layout (digit buttons, operators, clear, backspace, equals), a results/display area, keyboard support, improved CSS styling (Windows-like visual feel), accessibility attributes, and tests to verify the new UI structure. Minimal JavaScript will be added to manage the keypad, populate hidden form fields expected by the server, handle keyboard events, and submit the form to the existing /calculate endpoint. Documentation (README) will be updated to describe the UI and keyboard shortcuts.

## Changes Requested
1. UI Overhaul — Windows-like calculator keypad, display and controls (visual & interaction)
2. Accessibility & Keyboard Support — keyboard shortcuts (0-9, ., +, -, *, /, Enter, Backspace, Esc)
3. Styling Improvements — replace CSS to match Windows-like calculator style and responsive layout
4. Documentation Update — README to document new UI layout and keyboard shortcuts
5. Tests — Add automated tests verifying UI structure and static assets linked; add manual UI test cases for interactive behavior

---

## Detailed Implementation Plan

Note: Project root path (absolute): C:\Users\balas\Documents\Projects\webcalculator

### Change #1: UI Overhaul — Windows-like keypad & display
**Type**: New Feature / Improvement

**User Request**:
"can you hence the UI/UX part like what we have in windows calculator. So it is easier for the users"

**Implementation Steps for Developer**:

1. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\templates\index.html
   - Action: Replace entire file content with a Windows-like calculator UI that includes:
     - A visible display area with id="display"
     - A grid of buttons for digits (0-9), decimal point, operators (+, -, *, /), equals (=), clear (C), backspace (←)
     - Hidden form inputs named "a", "b", and "operator" (IDs input-a, input-b, input-operator) used to submit to /calculate
     - A form that will be submitted by JavaScript when the user presses '=' or chooses to submit
   - Location: Replace the existing webcalculator/templates/index.html file entirely.
   - Code details: Replace with the exact content below (copy exactly):

```html
<!-- FILE: webcalculator/templates/index.html (REPLACE ENTIRE FILE) -->
{% extends "base.html" %}
{% block content %}
  <div class="calc-app" role="application" aria-label="Web Calculator">
    <div class="calc-window">
      <div class="display" id="display" aria-live="polite" aria-atomic="true">0</div>
      <form id="calc-form" action="/calculate" method="post" novalidate>
        <!-- Hidden inputs used to submit to server -->
        <input type="hidden" name="a" id="input-a" value="">
        <input type="hidden" name="b" id="input-b" value="">
        <input type="hidden" name="operator" id="input-operator" value="">

        <!-- Keypad -->
        <div class="keypad" role="group" aria-label="Calculator keypad">
          <!-- First row: Clear, Backspace, Divide -->
          <button type="button" class="btn func" data-action="clear" aria-label="Clear (Escape)">C</button>
          <button type="button" class="btn func" data-action="backspace" aria-label="Backspace (Backspace)">←</button>
          <button type="button" class="btn op" data-op="/" aria-label="Divide ( / )">÷</button>

          <!-- Digits and multiply -->
          <button type="button" class="btn digit" data-digit="7">7</button>
          <button type="button" class="btn digit" data-digit="8">8</button>
          <button type="button" class="btn digit" data-digit="9">9</button>
          <button type="button" class="btn op" data-op="*" aria-label="Multiply ( * )">×</button>

          <button type="button" class="btn digit" data-digit="4">4</button>
          <button type="button" class="btn digit" data-digit="5">5</button>
          <button type="button" class="btn digit" data-digit="6">6</button>
          <button type="button" class="btn op" data-op="-" aria-label="Minus ( - )">−</button>

          <button type="button" class="btn digit" data-digit="1">1</button>
          <button type="button" class="btn digit" data-digit="2">2</button>
          <button type="button" class="btn digit" data-digit="3">3</button>
          <button type="button" class="btn op equal-col" data-op="+" aria-label="Plus ( + )">＋</button>

          <!-- Bottom row: 0, ., equals -->
          <button type="button" class="btn digit zero" data-digit="0">0</button>
          <button type="button" class="btn digit" data-digit=".">.</button>
          <button type="button" class="btn func equal" data-action="equals" aria-label="Equals (Enter)">=</button>
        </div>
      </form>
      <div class="hint">
        <small>Keyboard: 0-9 . + - * / | Enter = compute | Backspace = ← | Esc = C</small>
      </div>
    </div>
  </div>
{% endblock %}
```

2. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\templates\base.html
   - Action: Add script include for new UI JavaScript file and ensure CSS link exists.
   - Location: Insert script tag immediately before closing </head> tag, after existing <link rel="stylesheet" ...>.
   - Code details: Find the existing <link rel="stylesheet" href="/static/css/style.css"> line and add the following line directly after it:

```html
  <script src="/static/js/ui.js" defer></script>
```

   - If base.html already includes other scripts, ensure ui.js is added with defer attribute.

3. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\static\js\ui.js
   - Action: Create new file.
   - Location: New file at exact path above.
   - Code details: Add the JavaScript to implement keypad input, manage the display, maintain input state (operand A, operator, operand B), handle Clear, Backspace, Equals, and submit the hidden form to /calculate. Exact file content follows (copy exactly):

```javascript
// FILE: webcalculator/static/js/ui.js
// Minimal JS to support Windows-like keypad UI
(() => {
  'use strict';

  // Elements
  const displayEl = document.getElementById('display');
  const inputA = document.getElementById('input-a');
  const inputB = document.getElementById('input-b');
  const inputOp = document.getElementById('input-operator');
  const form = document.getElementById('calc-form');
  const keypad = document.querySelector('.keypad');

  // State: mode = 'a' | 'b' | 'result'
  let mode = 'a';
  let a = ''; // string for first operand
  let b = ''; // string for second operand
  let op = ''; // operator string, one of + - * /
  let justComputed = false;

  function updateDisplay() {
    if (mode === 'a') {
      displayEl.textContent = a === '' ? '0' : a;
    } else if (mode === 'b') {
      displayEl.textContent = b === '' ? '0' : b;
    } else {
      displayEl.textContent = a === '' ? '0' : a;
    }
  }

  function pressDigit(d) {
    if (justComputed) {
      // if user enters digit immediately after result, start new calc
      a = '';
      b = '';
      op = '';
      mode = 'a';
      justComputed = false;
    }

    if (mode === 'a') {
      if (d === '.' && a.includes('.')) return;
      a = (a === '0' && d !== '.') ? d : (a + d);
    } else if (mode === 'b') {
      if (d === '.' && b.includes('.')) return;
      b = (b === '0' && d !== '.') ? d : (b + d);
    }
    updateDisplay();
  }

  function setOperator(selectedOp) {
    if (a === '' && selectedOp !== null) {
      // if no a yet, assume 0 as first operand
      a = '0';
    }
    if (mode === 'b' && b !== '') {
      // chaining: compute a op b first then set new op
      computeAndSetResult();
    }
    op = selectedOp;
    mode = 'b';
    justComputed = false;
    updateDisplay();
  }

  function clearAll() {
    a = '';
    b = '';
    op = '';
    mode = 'a';
    justComputed = false;
    updateDisplay();
  }

  function backspace() {
    if (mode === 'b' && b.length > 0) {
      b = b.slice(0, -1);
    } else if (mode === 'a' && a.length > 0) {
      a = a.slice(0, -1);
    }
    updateDisplay();
  }

  function computeAndSetResult() {
    // Populate hidden fields and submit form (POST to server)
    // If b is empty and an operator exists, treat b as a (so 2 + = => 4)
    const payloadA = a === '' ? '0' : a;
    const payloadB = (b === '') ? payloadA : b;
    inputA.value = payloadA;
    inputB.value = payloadB;
    inputOp.value = op || '+';
    // Submit the form programmatically
    form.submit();
  }

  // Handle equals action locally by submitting the form
  function equalsAction() {
    if (!op) {
      // nothing to compute; if we have single number show it
      updateDisplay();
      return;
    }
    computeAndSetResult();
    justComputed = true;
    mode = 'a';
  }

  // Click handler for keypad buttons
  keypad && keypad.addEventListener('click', (ev) => {
    const btn = ev.target.closest('button');
    if (!btn) return;
    ev.preventDefault();
    if (btn.classList.contains('digit')) {
      const d = btn.getAttribute('data-digit');
      pressDigit(d);
    } else if (btn.classList.contains('op') && btn.hasAttribute('data-op')) {
      const selectedOp = btn.getAttribute('data-op');
      setOperator(selectedOp);
    } else if (btn.classList.contains('func')) {
      const action = btn.getAttribute('data-action');
      if (action === 'clear') clearAll();
      else if (action === 'backspace') backspace();
    } else if (btn.classList.contains('equal') || btn.classList.contains('equal-col')) {
      equalsAction();
    }
  });

  // Keyboard support
  window.addEventListener('keydown', (ev) => {
    const key = ev.key;
    if (/^[0-9]$/.test(key)) {
      ev.preventDefault();
      pressDigit(key);
    } else if (key === '.') {
      ev.preventDefault();
      pressDigit('.');
    } else if (key === 'Enter') {
      ev.preventDefault();
      equalsAction();
    } else if (key === 'Backspace') {
      ev.preventDefault();
      backspace();
    } else if (key === 'Escape') {
      ev.preventDefault();
      clearAll();
    } else if (key === '+' || key === '-' || key === '*' || key === '/') {
      ev.preventDefault();
      setOperator(key);
    }
  });

  // On initial load, set display
  updateDisplay();
})();
```

   - Notes:
     - The JS submits the existing server form to /calculate using hidden inputs named a, b, operator exactly as server expects.
     - This approach keeps server-side code unchanged.
     - The UI handles chained operations by submitting to server when an operator is pressed after entering a second operand (will compute a op b server-side). For simplicity we submit only on equals; if immediate chaining is desired, the code already attempts to compute by submitting — leave as is or refine later.

**Testing Requirements for Tester**:
- Add test: test_index_contains_display_and_keypad() in tests/test_ui_structure.py
- Test scenario: GET / returns 200 and response HTML includes:
  - id="display"
  - hidden inputs with ids input-a, input-b, input-operator
  - at least 10 buttons with class "digit" and data-digit attributes 0-9
  - operator buttons with class "op" and data-op attributes for "+", "-", "*", "/"
  - a button with data-action="clear" and one with data-action="backspace"
  - script tag for /static/js/ui.js is present
- Expected result:
  - Response status 200
  - Assertions for presence of expected strings/elements (see test content below in Tests section)

**Acceptance Criteria**:
- [ ] Index page displays a calculator display element with id="display"
- [ ] Keypad contains digit buttons 0–9, '.', operator buttons + - * /, C, ←, and =
- [ ] Hidden form inputs 'a', 'b', 'operator' exist and are populated by JS before submission
- [ ] No server-side changes needed to accept form submissions from new UI

---

### Change #2: Accessibility & Keyboard Support
**Type**: Improvement

**User Request**:
"can you hence the UI/UX part like what we have in windows calculator. So it is easier for the users"

**Implementation Steps for Developer**:

1. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\templates\index.html
   - Action: (Already applied above) Ensure aria-labels and aria-live are present in the display and keypad markup. The replaced index.html already includes:
     - role="application" and aria-label on outer container
     - aria-live="polite" and aria-atomic="true" on display
     - aria-labels on operator buttons and hint text explaining keyboard shortcuts

2. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\static\js\ui.js
   - Action: (Already created) Ensure JS includes keyboard event handlers for 0-9, '.', '+', '-', '*', '/', Enter, Backspace, Esc. The file content provided above includes these handlers.
   - Location: whole file, new file as described.

**Testing Requirements for Tester**:
- Manual test case: "Keyboard input test"
  - Steps:
    1. Start the server and open http://127.0.0.1:5000/
    2. Focus the browser window and type '1', '2', '3', '+' , '4', '5', '6', Enter
    3. Observe: browser posts to /calculate and result page shows "123 + 456 = 579"
  - Expected result: Correct calculation performed server-side and result displayed.

- Manual test case: "Backspace & Clear"
  - Steps:
    1. Type '1','2','3', then press Backspace key
    2. Observe display becomes "12"
    3. Press Escape key
    4. Observe display resets to "0"
  - Expected result: Backspace removes a digit; Escape clears the state.

**Acceptance Criteria**:
- [ ] Keyboard inputs (0-9, ., +, -, *, /, Enter, Backspace, Esc) operate as described in manual tests
- [ ] Display updates promptly for typed digits and shows result after Enter
- [ ] Accessibility attributes present (aria-live on display, aria-labels on buttons)

---

### Change #3: Styling Improvements (Windows-like look)
**Type**: Improvement

**Implementation Steps for Developer**:

1. File: C:\Users\balas\Documents\Projects\webcalculator\webcalculator\static\css\style.css
   - Action: Replace entire file content with updated CSS to visually resemble Windows calculator: neutral background, card container, grid keypad with larger buttons, hover/focus states, accessible color contrast, responsive layout.
   - Location: Replace existing static/css/style.css entirely.
   - Code details: Replace with this exact content:

```css
/* FILE: webcalculator/static/css/style.css (REPLACE ENTIRE FILE) */
/* A modern, compact Windows-like calculator style */

:root {
  --bg: #f3f4f6;
  --card: #ffffff;
  --muted: #6b7280;
  --accent: #0b5ed7; /* blue accent */
  --accent-dark: #084298;
  --op-bg: #f59e0b;
  --op-bg-dark: #b45309;
  --danger-bg: #ef4444;
  --btn-radius: 6px;
  --btn-font: 1.1rem;
}

html, body {
  height: 100%;
  margin: 0;
  font-family: "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  background: linear-gradient(180deg, var(--bg), #eef2ff 120%);
  color: #111827;
}

.container { max-width: 900px; margin: 1.5rem auto; padding: 0 1rem; }

.calc-app { display: flex; justify-content: center; align-items: center; padding: 1rem; }
.calc-window {
  width: 360px;
  background: var(--card);
  border-radius: 12px;
  box-shadow: 0 6px 24px rgba(15, 23, 42, .08);
  padding: 16px;
  box-sizing: border-box;
}

/* Display */
.display {
  height: 72px;
  background: linear-gradient(180deg, #f9fafb, #f3f4f6);
  border-radius: 8px;
  padding: 12px;
  text-align: right;
  font-size: 1.5rem;
  font-weight: 600;
  color: #0f172a;
  overflow: hidden;
  white-space: nowrap;
}

/* Keypad grid */
.keypad {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: 56px;
  gap: 10px;
  margin-top: 12px;
}

/* Buttons */
.btn {
  border: none;
  border-radius: var(--btn-radius);
  font-size: var(--btn-font);
  cursor: pointer;
  transition: transform .06s ease, box-shadow .06s ease;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: #f8fafc;
  color: #0f172a;
  box-shadow: 0 2px 0 rgba(15,23,42,0.04);
}

.btn:active { transform: translateY(1px); }
.btn:focus { outline: 3px solid rgba(11,94,215,0.12); }

/* Special styles */
.btn.op {
  background: var(--op-bg);
  color: #fff;
  font-weight: 700;
}
.btn.op:hover { background: var(--op-bg-dark); }

.btn.func {
  background: #e6edf9;
  color: var(--accent-dark);
}

.btn.equal {
  background: var(--accent);
  color: #fff;
  grid-column: 3 / 5;
  font-weight: 700;
}
.btn.equal:hover { background: var(--accent-dark); }

/* Zero button wider */
.btn.zero {
  grid-column: 1 / 3;
  justify-content: flex-start;
  padding-left: 24px;
}

/* Responsive tweak */
@media (max-width: 420px) {
  .calc-window { width: 320px; padding: 12px; }
  .display { height: 64px; font-size: 1.25rem; }
  .keypad { grid-auto-rows: 52px; gap: 8px; }
}

/* hint text */
.hint { margin-top: 10px; color: var(--muted); font-size: 0.85rem; text-align: center; }
```

**Testing Requirements for Tester**:
- Visual check: Start server and visit http://127.0.0.1:5000/
  - Verify display size, keypad layout, button sizes, and responsive behavior (shrink window to mobile width).
  - Verify hover and focus outlines on buttons (keyboard tab navigation).
- Automated test: test_index_references_css() in tests/test_ui_structure.py
  - Verify HTML includes link to /static/css/style.css
  - Expected result: HTML contains '/static/css/style.css'

**Acceptance Criteria**:
- [ ] UI visually resembles a compact calculator with a display, grid keypad, and large buttons
- [ ] Buttons respond on hover/focus and have accessible focus outlines
- [ ] Layout adapts to narrow view (mobile) without UI breakage

---

### Change #4: Documentation Update (README)
**Type**: Documentation

**User Request**:
"can you hence the UI/UX part like what we have in windows calculator. So it is easier for the users"

**Implementation Steps for Developer**:

1. File: C:\Users\balas\Documents\Projects\webcalculator\README.md
   - Action: Insert new section describing the updated UI and keyboard shortcuts.
   - Location: Find the "Web UI" or "Web UI:" subsection and add the following paragraph immediately under the "Web UI" heading or the existing UI example section. If exact heading not found, add under "Usage examples" or after "Quick start".
   - Code details: Insert this exact text (copy exactly):

```
Enhanced UI (Windows-style keypad)

The web UI has been updated to a Windows-style keypad with a numeric display, digit buttons (0–9), decimal point ".", operator keys (+, −, ×, ÷), Clear (C), Backspace (←) and Equals (=). You can use the mouse/touch or your keyboard.

Keyboard shortcuts:
- Digits: 0–9
- Decimal: .
- Operators: + - * /
- Enter: compute (equals)
- Backspace: delete last digit
- Esc: clear (reset)

The UI submits a POST to /calculate (server-side) using hidden form fields 'a', 'b', and 'operator' so server behavior is unchanged. This makes the calculator accessible and easy to use for both mouse and keyboard users.
```

**Testing Requirements for Tester**:
- Confirm that README now contains phrase "Enhanced UI (Windows-style keypad)" and the keyboard shortcuts listed.
- Add a simple unit test that README contains the phrase (optional) — not required but can be done manually.

**Acceptance Criteria**:
- [ ] README contains the "Enhanced UI (Windows-style keypad)" paragraph and keyboard shortcuts

---

### Change #5: Tests — Automated & Manual UI tests
**Type**: Tests

**User Request**:
"can you hence the UI/UX part like what we have in windows calculator. So it is easier for the users"

**Implementation Steps for Developer**:

1. File: C:\Users\balas\Documents\Projects\webcalculator\tests\test_ui_structure.py
   - Action: Create new test file with tests that assert presence of UI elements and static assets.
   - Location: New file in tests/ directory.
   - Code details: Add the following test content (copy exactly):

```python
# FILE: tests/test_ui_structure.py
def test_index_contains_display_and_keypad(client):
    res = client.get("/")
    assert res.status_code == 200
    html = res.get_data(as_text=True)
    # display exists
    assert 'id="display"' in html
    # hidden inputs
    assert 'id="input-a"' in html
    assert 'id="input-b"' in html
    assert 'id="input-operator"' in html
    # digits 0-9 present as data-digit
    for d in range(10):
        assert f'data-digit="{d}"' in html
    # operators present
    for op in ('+', '-', '*', '/'):
        assert f'data-op="{op}"' in html
    # clear and backspace
    assert 'data-action="clear"' in html
    assert 'data-action="backspace"' in html

def test_index_references_static_assets(client):
    res = client.get("/")
    html = res.get_data(as_text=True)
    assert '/static/css/style.css' in html
    assert '/static/js/ui.js' in html
```

   - Note: This test uses the existing client fixture in tests/test_app.py. If that fixture is not globally available, add fixtures or import accordingly. The existing tests/test_app.py provides an app and client fixture; pytest will find fixtures across test files.

2. Update tests/test_app.py (no functional changes required) — keep it unchanged. The new UI retains server form fields and behavior, so existing tests that post to /calculate and /api/calculate remain valid.

**Testing Requirements for Tester**:
- Run pytest -q
- Expected result: All previous tests pass and new tests in test_ui_structure.py pass.
- If tests fail because static files are not served in test context, ensure create_app() uses Flask static_folder correctly (app creation in webcalculator/app.py already sets static_folder to package static path).

**Acceptance Criteria**:
- [ ] pytest passes all tests including new UI structure tests
- [ ] Tests validate presence of display and required button attributes

---

## Files to Change
- C:\Users\balas\Documents\Projects\webcalculator\webcalculator\templates\index.html
  - Replace entire file with provided Windows-style keypad content (see Change #1).
- C:\Users\balas\Documents\Projects\webcalculator\webcalculator\templates\base.html
  - Insert <script src="/static/js/ui.js" defer></script> right after existing stylesheet link.
- C:\Users\balas\Documents\Projects\webcalculator\webcalculator\static\css\style.css
  - Replace entire file with new CSS content (see Change #3).
- C:\Users\balas\Documents\Projects\webcalculator\README.md
  - Insert new "Enhanced UI (Windows-style keypad)" paragraph under Web UI / Usage sections (see Change #4).

## Files to Create
- C:\Users\balas\Documents\Projects\webcalculator\webcalculator\static\js\ui.js
  - Purpose: Keypad behavior, keyboard handling, populate hidden fields and submit the form (see Change #1 and #2).
  - Content: Full JS snippet provided above.
- C:\Users\balas\Documents\Projects\webcalculator\tests\test_ui_structure.py
  - Purpose: Automated tests that verify UI static structure and asset inclusion (see Change #5).
  - Content: Test file content provided above.

## Implementation Order
1. Phase 1: Add static JS file and updated CSS
   - Create webcalculator/static/js/ui.js and replace static/css/style.css.
   - Why: Templates will reference these assets; adding them first ensures no 404s when loading the page. JS contains logic used by the UI.

2. Phase 2: Update base.html and index.html templates
   - Modify base.html to include <script src="/static/js/ui.js" defer></script>.
   - Replace index.html with the new Windows-like keypad markup.
   - Why: Templates reference static assets and depend on JS/CSS being present.

3. Phase 3: Add tests
   - Create tests/test_ui_structure.py and run pytest.
   - Why: Ensure UI structure is discoverable and static files are linked properly before manual QA.

4. Phase 4: Update README
   - Insert the new documentation block describing UI and keyboard shortcuts.
   - Why: After UI implemented, update docs to reflect user-facing behavior.

5. Phase 5: Manual QA & Usability testing
   - Tester performs keyboard/manual checks and visual verification.
   - Why: Interactive behavior requires manual user acceptance and functional verification against real browser behavior.

## Important Notes
- Dependencies: None new. We use vanilla JavaScript and CSS — no npm or extra Python packages required.
- Breaking changes to watch for:
  - None to server API: the JS uses hidden form inputs 'a', 'b', 'operator' and submits to the same /calculate endpoint; the server-side code requires no change.
  - Tests that depend on exact HTML markup of previous index.html must be updated if they assert older content. Existing tests were written to check for numbers in result pages and POST API; those remain valid.
- Integration considerations:
  - Flask serves static files from the package static folder; app.create_app in webcalculator/app.py already sets static_folder appropriately. In development and tests, Flask's test client will serve templates and static paths; ensure create_app config is used in tests (existing tests do so).
  - If your web server or reverse proxy caches static assets aggressively, you may need to clear browser cache to see new CSS/JS.

---

## Testing Plan (Detailed)

Automated tests to add:
- File: C:\Users\balas\Documents\Projects\webcalculator\tests\test_ui_structure.py
  - Tests included (see file content above):
    - test_index_contains_display_and_keypad()
      - Scenario: GET /
      - Expected: 200; HTML contains id="display", hidden inputs (input-a, input-b, input-operator); digits 0-9 and operator buttons; clear/backspace present.
    - test_index_references_static_assets()
      - Scenario: GET /
      - Expected: HTML includes '/static/css/style.css' and '/static/js/ui.js'

Existing tests to run (no modification required):
- tests/test_calculator.py — verify calculator logic unchanged
- tests/test_app.py — existing integration tests (GET /, POST /calculate, POST /api/calculate) should still pass

Manual UI tests (Tester):
- Test name: Keyboard calculation test
  - Steps: Open UI, type "123", "+", "456", Enter
  - Expected: Result page shows "123 + 456 = 579"
- Test name: Mouse keypad calculation test
  - Steps: Click buttons '1','2','3','+', '4','5','6', '='
  - Expected: Result page shows "123 + 456 = 579"
- Test name: Backspace and Clear
  - Steps: Type "12", Backspace (←), expect "1"; Press 'C', expect '0'
- Test name: Decimal inputs
  - Steps: Type "1.5", "*", "2", Enter
  - Expected: Result "1.5 × 2 = 3.0" (server decimal formatting may vary — check numeric correctness)
- Test name: Accessibility
  - Steps: Tab through buttons; ensure focus outlines and aria announcements; screen reader should read display content changes (aria-live)
  - Expected: Focus moves predictably; display updates are announced

Test execution commands:
- Activate virtualenv:
  - venv\Scripts\activate
- Install dependencies (if not already installed):
  - pip install -r requirements.txt
- Run tests:
  - pytest -q

Expected pytest outcome:
- All tests pass, including tests/test_ui_structure.py.

## Files Added or Modified Manifest (Summary)

- Modified:
  - webcalculator/templates/index.html — REPLACED with keypad UI
  - webcalculator/templates/base.html — ADDED script include for /static/js/ui.js
  - webcalculator/static/css/style.css — REPLACED for new styles
  - README.md — UPDATED to include "Enhanced UI (Windows-style keypad)" section

- Created:
  - webcalculator/static/js/ui.js — New JS for keypad behavior and keyboard handling
  - tests/test_ui_structure.py — New tests verifying UI structure

## Success Criteria
- [ ] Index page shows Windows-like calculator UI with display and keypad (digits 0-9, ., +, -, *, /, C, ←, =)
- [ ] Keyboard shortcuts work: 0-9, ., +, -, *, /, Enter, Backspace, Esc — manual acceptance by Tester
- [ ] Hidden inputs input-a, input-b, input-operator are populated before submitting to server and server returns correct results
- [ ] All automated tests (including new UI tests) pass: pytest exit code 0
- [ ] README includes updated UI description and keyboard shortcuts
- [ ] No breaking change to API or existing server-side calculation logic

---

If the Developer or Tester prefers, I can now:
- Provide the exact full-file content for base.html modification patch (if base.html differs from earlier provided content) — but the index.html replacement and ui.js + style.css content above are complete and ready to paste.
- Provide a small debug checklist for QA if any test fails (e.g., check that static folder path in create_app() points to webcalculator/static and that Flask serves static assets when using test client).

END OF IMPROVEMENT PLAN.