# KVC-BASIC

A small Assembly-inspired interpreter written in Python. KVC-BASIC reads `.kbs` source files, parses a simple set of instructions, and executes them in order.

## Requirements

- Python 3.10+ (uses structural pattern matching)
- No third-party dependencies

## Getting started

Clone the repository:

```bash
git clone https://github.com/FranekKvcux/KVC-BASIC.git
cd KVC-BASIC
```

Run the included example:

```bash
python interpreter.py examples/basic_demo.kbs
```

Expected output:

```text
Result: 50
```

You can also create your own `.kbs` file and pass its path to the interpreter:

```bash
python interpreter.py path/to/your_program.kbs
```

The interpreter currently expects a source file with the `.kbs` extension.

## Language reference

Each instruction is written on its own line. Instructions and keywords are uppercase.

| Instruction | Syntax | Description |
| --- | --- | --- |
| `SET` | `SET name number` | Creates or assigns a numeric variable. |
| `ADD` | `ADD name value` | Adds a number or another variable to a variable. |
| `SUB` | `SUB name value` | Subtracts a number or another variable from a variable. |
| `MUL` | `MUL name value` | Multiplies a variable by a number or another variable. |
| `DIV` | `DIV name value` | Divides a variable by a number or another variable. |
| `OUT` | `OUT value` or `OUT "text"` | Prints a variable's value or a text string. |
| `IN` | `IN type name` | Reads a value from the user and stores it in a variable. |
| `IF` | `IF left operator right` | Starts a conditional block. The block runs when the condition is true. |
| `ELSE` | `ELSE` | Runs if condition `IF` is False |
| `ENDIF` | `ENDIF` | Ends an `IF` block. |

### IN types

The `IN` instruction reads a line from standard input and converts it to the specified type:

| Type | Syntax example | Stored value |
| --- | --- | --- |
| Integer | `IN INT age` | An integer (`int`) |
| Floating-point number | `IN FLOAT price` | A floating-point number (`float`) |
| String | `IN STR name` | Text (`str`) |

The type comes first, followed by the variable name. For example, `IN INT age` waits for the user to enter a value, then stores the converted integer in the `age` variable. The entered value must be valid for the selected type.

### Comparison operators

KVC-BASIC currently supports these operators in `IF` conditions:

| Operator | Meaning |
| --- | --- |
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

An `IF` block must be closed with `ENDIF`. When its condition is false, the instructions inside the block are skipped.

A semicolon (`;`) introduces a comment. Text output supports the `\\n` escape sequence for a newline.

## Example program

The following program is available at [`examples/basic_demo.kbs`](examples/basic_demo.kbs):

```basic
; A short KVC-BASIC example
SET x 15
SET y 10

ADD x y
MUL x 2

OUT "Result: "
OUT x
OUT "\\n"
```

### Input example

This program asks the user to enter their age and then prints the value:

```basic
OUT "Enter your age: "
IN INT age
OUT "Your age is: "
OUT age
OUT "\\n"
```

### Conditional example

```basic
SET score 75

IF score >= 50
OUT "You passed!"
ELSE
OUT "You failed!"
ENDIF
```

The message is printed only when `score` is greater than or equal to `50`.

Run a `.kbs` program with:

```bash
python interpreter.py path/to/your_program.kbs
```

## Project structure

```text
KVC-BASIC/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── config.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── examples/
│   └── basic_demo.kbs
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── interpreter.py
└── parser.py
```

### Main files and directories

| Path | Purpose |
| --- | --- |
| `interpreter.py` | Entry point: loads a `.kbs` file, runs the parser, and executes the resulting instructions. |
| `parser.py` | Converts KVC-BASIC source code into instructions the interpreter can execute. |
| `examples/` | Contains example KVC-BASIC programs; currently includes `basic_demo.kbs`. |
| `.github/ISSUE_TEMPLATE/` | Issue templates for bug reports and feature requests, plus issue-form configuration. |
| `.github/PULL_REQUEST_TEMPLATE.md` | Template to help contributors describe pull requests. |
| `.gitignore` | Excludes Python cache files, virtual environments, local environment files, and common editor files. |
| `CONTRIBUTING.md` | Guidelines for contributing to the project. |
| `CODE_OF_CONDUCT.md` | Community participation guidelines. |
| `SECURITY.md` | Instructions and policy for reporting security issues. |
| `LICENSE` | The project's Unlicense terms. |
| `README.md` | Project overview, setup instructions, language reference, and examples. |

## In plan to add
| Instruction | Description |
| --- | --- |
| `LOOP` | Loop forever |
| `ENDLOOP` | End of LOOP |
| `JMP .label` | Jump to the label |
| `.label` | Create a label |
| `SBR name` | Create a subroutine |
| `CAL name ` | Call a subroutine |

## Current scope

KVC-BASIC is an early, minimal interpreter. It currently supports numeric variables, basic arithmetic, output, user input with `IN` (`INT`, `FLOAT`, and `STR`), and simple conditional blocks using `IF` and `ENDIF`. Loops and `ELSE` blocks are not implemented yet.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. The repository also includes a [Code of Conduct](CODE_OF_CONDUCT.md) and a [Security Policy](SECURITY.md).

## License

KVC-BASIC is released under the [Unlicense](LICENSE), placing the work in the public domain to the extent permitted by law. See the `LICENSE` file for the complete terms.
