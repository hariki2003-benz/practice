<!-- Auto-generated. Tailor further if project grows. -->
# Copilot / AI Agent Instructions

Purpose: quick, actionable guidance for AI coding agents working in this workspace.

- Repo state: small/minimal. Current file of interest: `/.vscode/pyfirst.py` (a short Python script that assigns and prints a variable).
- Major components: none discovered. No `src/`, `tests/`, or CI configs present.

How to start working
- Inspect `/.vscode/pyfirst.py` to confirm intent before changing: it currently contains `a = 5` and `print(a)`.
- Ask clarifying questions if the task requires adding new structure (packages, tests, build files) — do not assume architecture.

Running and debugging
- This is a Python project with no virtualenv or dependencies. Run the script in Windows PowerShell with:

```powershell
python .vscode\pyfirst.py
```

- If `python` is not found, ask the user whether they use a virtual environment or a specific interpreter path.

Conventions observed (use these when making edits)
- Keep changes minimal and focused: create a new top-level directory (e.g., `src/`) only when a feature legitimately requires it.
- Use Windows PowerShell command examples in docs and PR descriptions (this workspace is on Windows).

Committing & PRs
- Create small, reviewable commits with descriptive messages. Example: `feat: add calculator module` or `fix: correct import in pyfirst`.
- If adding runtime dependencies, include a `requirements.txt` at the repo root and a short README snippet explaining how to install.

When creating new code
- Add a brief README or a top-level comment explaining the component's purpose and how to run it.
- If adding multiple files, include a minimal test or run script so reviewers can verify behavior quickly.

What not to assume
- There is no CI/CD, packaging, or testing framework present. Do not add complex integrations without asking the user.
- Do not change global or system settings on the user's machine.

Examples (concrete)
- Small change: to modify the script to print a different value, edit `/.vscode/pyfirst.py` and run it via the PowerShell command above.
- Add a simple module: create `src/` with `src/main.py`, include a `requirements.txt` if dependencies are required, and provide a one-line run example in the README.

If you need more information
- Ask which Python interpreter and environment the user prefers (system `python`, `python3`, or a venv/conda env).
- Ask whether the user wants tests, CI, or packaging before adding them.

Contacting the user
- For any non-trivial change, present a short plan (2–4 bullets) and ask for confirmation before implementing.

End of file.
