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
