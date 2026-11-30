(() => {
  const article = document.querySelector("article.prose[data-code-copy]");

  if (!article || !window.isSecureContext || !navigator.clipboard?.writeText) {
    return;
  }

  const messages = {
    copy: article.dataset.codeCopy,
    copied: article.dataset.codeCopied,
    failed: article.dataset.codeCopyFailed,
  };
  const svgNamespace = "http://www.w3.org/2000/svg";

  const iconPaths = {
    copy: [
      "M9 12h3.75M9 15h3.75M9 18h3.75m3 .75H18a2.25 2.25 0 0 0 2.25-2.25V6.108c0-1.135-.845-2.098-1.976-2.192a48.424 48.424 0 0 0-1.123-.08m-5.801 0c-.065.21-.1.433-.1.664 0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75 2.25 2.25 0 0 0-.1-.664m-5.8 0A2.251 2.251 0 0 1 13.5 2.25H15c1.012 0 1.867.668 2.15 1.586m-5.8 0c-.376.023-.75.05-1.124.08C9.095 4.01 8.25 4.973 8.25 6.108V8.25m0 0H4.875c-.621 0-1.125.504-1.125 1.125v11.25c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V9.375c0-.621-.504-1.125-1.125-1.125H8.25Z",
      "M6.75 12h.008v.008H6.75V12Zm0 3h.008v.008H6.75V15Zm0 3h.008v.008H6.75V18Z",
    ],
    copied: ["M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"],
    failed: ["M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"],
  };

  function icon(name) {
    const svg = document.createElementNS(svgNamespace, "svg");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("stroke-width", "1.5");
    svg.setAttribute("viewBox", "0 0 24 24");

    for (const pathData of iconPaths[name]) {
      const path = document.createElementNS(svgNamespace, "path");
      path.setAttribute("d", pathData);
      svg.append(path);
    }

    return svg;
  }

  function setButtonState(button, name, label) {
    button.replaceChildren(icon(name));
    button.setAttribute("aria-label", label);
    button.title = label;
  }

  for (const pre of article.querySelectorAll("pre")) {
    const code = pre.querySelector(":scope > code");

    if (!code) {
      continue;
    }

    const button = document.createElement("button");
    const status = document.createElement("span");
    let resetTimer;

    button.className = "code-copy-button";
    button.type = "button";
    setButtonState(button, "copy", messages.copy);

    status.className = "sr-only";
    status.setAttribute("aria-atomic", "true");
    status.setAttribute("role", "status");

    pre.classList.add("has-code-copy");
    pre.append(button);
    pre.after(status);

    button.addEventListener("click", async () => {
      window.clearTimeout(resetTimer);
      button.disabled = true;

      try {
        await navigator.clipboard.writeText(code.textContent);
        setButtonState(button, "copied", messages.copied);
        status.textContent = messages.copied;
        resetTimer = window.setTimeout(() => {
          setButtonState(button, "copy", messages.copy);
          status.textContent = "";
          button.disabled = false;
        }, 2000);
      } catch {
        setButtonState(button, "failed", messages.failed);
        status.textContent = messages.failed;
        button.disabled = false;
      }
    });
  }
})();
