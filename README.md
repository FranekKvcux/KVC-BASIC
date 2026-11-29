# KVC-BASIC

A small BASIC-inspired interpreter written in Python. KVC-BASIC reads `.kbs` source files, parses a simple set of instructions, and executes them in order.

## Requirements

- Python 3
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

Run it with:

```bash
python interpreter.py examples/basic_demo.kbs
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

- `interpreter.py` — executes parsed instructions.
- `parser.py` — parses `.kbs` source code.
- `examples/` — contains example BASIC programs.
- `.github/` — contains GitHub issue and pull request templates.

Python bytecode, cache directories, virtual environments, and local editor files are excluded through `.gitignore`.

## Current scope

KVC-BASIC is an early, minimal interpreter. The implemented instruction set covers numeric variables, basic arithmetic, and output. It does not currently include control-flow features such as conditions or loops.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. The repository also includes a [Code of Conduct](CODE_OF_CONDUCT.md) and a [Security Policy](SECURITY.md).

## License

KVC-BASIC is released under the [Unlicense](LICENSE), placing the work in the public domain to the extent permitted by law. See the `LICENSE` file for the complete terms.
