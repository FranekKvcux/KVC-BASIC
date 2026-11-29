# Contributing to KVC-BASIC

Thank you for your interest in contributing to KVC-BASIC! Contributions of all kinds are welcome, including bug reports, documentation improvements, examples, and code changes.

KVC-BASIC is a small BASIC-inspired interpreter written in Python. Please keep contributions focused on the project's goal: a simple, readable interpreter with a clear and consistent language.

## Getting started

### Requirements

- Python 3
- Git

The project currently has no third-party Python dependencies.

### Set up your local copy

1. Fork the repository on GitHub.
2. Clone your fork:

   ```bash
   git clone https://github.com/<your-username>/KVC-BASIC.git
   cd KVC-BASIC
   ```

3. Create a branch for your change:

   ```bash
   git switch -c feature/short-description
   ```

4. Make your changes and test them locally.

To run a BASIC program:

```bash
python interpreter.py program.kbs
```

The interpreter currently expects input files with the `.kbs` extension.

## What can I contribute?

Examples of welcome contributions include:

- Fixing bugs in parsing or execution.
- Improving error handling and input validation.
- Adding or improving language features.
- Adding example `.kbs` programs.
- Improving the README and other documentation.
- Adding automated tests without introducing unnecessary dependencies.

For larger changes or new language features, open an issue first to discuss the proposed syntax and behavior. This helps keep the language consistent.

## Development guidelines

### Python code

- Keep the code simple, readable, and consistent with the existing style.
- Use clear names for variables and functions.
- Prefer small, focused changes over unrelated refactoring.
- Avoid adding third-party dependencies unless they are genuinely needed.
- Handle invalid input deliberately rather than allowing confusing failures.
- Do not silently change the behavior of existing instructions.

### BASIC language

The currently documented instructions are:

| Instruction | Purpose |
| --- | --- |
| `SET` | Create or assign a numeric variable. |
| `ADD` | Add a value to a variable. |
| `SUB` | Subtract a value from a variable. |
| `MUL` | Multiply a variable by a value. |
| `DIV` | Divide a variable by a value. |
| `OUT` | Print a value or a string. |

When changing the language:

- Keep instruction names uppercase.
- Document the syntax and expected behavior of every new instruction.
- Consider how the parser and interpreter work together.
- Include a small `.kbs` example demonstrating the change.
- Consider edge cases, such as missing arguments, unknown variables, and invalid numeric values.

Do not introduce syntax that conflicts with existing instructions without discussing it first.

## Testing your changes

There is currently no established automated test suite. Until one is added, manually test changes before opening a pull request.

At minimum:

1. Run the interpreter with a valid `.kbs` program.
2. Check the behavior affected by your change.
3. Check relevant edge cases and invalid input.
4. Confirm that existing instructions still work.

For changes to arithmetic or output, use a small program that exercises the affected instructions. For parser changes, check comments, whitespace, and string output where relevant.

If you add automated tests, include instructions for running them in your pull request and keep setup straightforward.

## Reporting bugs

Before opening a bug report, check whether the issue has already been reported.

A useful bug report should include:

- A short, descriptive title.
- The Python version and operating system, if relevant.
- The exact `.kbs` input that reproduces the problem.
- The command used to run the interpreter.
- The expected behavior.
- The actual behavior and any error message.

Keep examples as small as possible while still reproducing the issue.

## Pull request process

1. Make sure your branch contains only changes related to the contribution.
2. Test your changes locally.
3. Update documentation and examples when behavior or syntax changes.
4. Commit your work with a clear message.
5. Push your branch to your fork.
6. Open a pull request against the repository's default branch.

A good pull request should:

- Explain **what** changed and **why**.
- Link the related issue, if one exists.
- Describe how the changes were tested.
- Include example input and output when changing language behavior.
- Avoid unrelated formatting changes or generated files.

Keep pull requests focused and reasonably small. Be open to feedback and be prepared to make revisions.

## Commit messages

Write short, descriptive commit messages. A simple prefix is encouraged:

- `feat: add a new BASIC instruction`
- `fix: handle invalid numeric input`
- `docs: improve language reference`
- `refactor: simplify instruction parsing`
- `test: add interpreter examples`

These prefixes are suggestions, not a strict requirement.

## Documentation

If your contribution changes user-visible behavior, update the relevant documentation in `README.md`.

When adding an instruction or changing syntax, document:

- Its name and syntax.
- What it does.
- Any important limitations.
- A working example.

## License

By contributing, you agree that your contribution may be distributed under the project's applicable license. Preserve existing copyright and license notices, and do not change the project's licensing terms as part of an unrelated contribution.

Please refer to the repository's `LICENSE` file for the license text.

## Questions

If you are unsure about a proposed change, open a GitHub issue before investing time in a large implementation.

Thank you for helping improve KVC-BASIC!
