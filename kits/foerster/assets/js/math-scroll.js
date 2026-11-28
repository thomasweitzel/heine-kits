// Only overflowing equations need an extra keyboard stop.
const equations = document.querySelectorAll('.katex-display, .katex:has(> math[display="block"])');
const label = document.body.dataset.mathScrollLabel;

function updateEquation(equation) {
  if (equation.scrollWidth > equation.clientWidth) {
    equation.setAttribute('tabindex', '0');
    equation.setAttribute('role', 'group');
    equation.setAttribute('aria-label', label);
  } else {
    equation.removeAttribute('tabindex');
    equation.removeAttribute('role');
    equation.removeAttribute('aria-label');
  }
}

const observer = new ResizeObserver(entries => {
  for (const entry of entries) updateEquation(entry.target);
});
for (const equation of equations) observer.observe(equation);
document.fonts.ready.then(() => equations.forEach(updateEquation));
