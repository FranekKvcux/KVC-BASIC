# KVC-BASIC

A small BASIC-inspired interpreter written in Python. KVC-BASIC reads `.kbs` source files, parses a simple set of instructions, and executes them in order.

## Requirements

- Python 3
- No third-party dependencies

## Getting started

1. Clone the repository:

   ```bash
   git clone https://github.com/FranekKvcux/KVC-BASIC.git
   cd KVC-BASIC
   ```

2. Run a BASIC program:

   ```bash
   python interpreter.py program.kbs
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

A semicolon (`;`) can be used to introduce a comment in a line.

## Example

Create a file named `program.kbs`:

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

Run it:

```bash
python interpreter.py program.kbs
```

Output:

```text
Result: 50
```

## Project structure

```text
KVC-BASIC/
├── interpreter.py   # Executes parsed instructions
├── parser.py        # Parses .kbs source code
└── program.kbs      # Example BASIC program
```

## Current scope

KVC-BASIC is an early, minimal interpreter. The implemented instruction set covers numeric variables, basic arithmetic, and output. It does not currently include control-flow features such as conditions or loops.

## License

KVC-BASIC is distributed under the **KVC-BASIC Permissive Attribution License 1.0**. You may use, modify, publish, distribute, and even sell copies or modified versions of the code, provided that you preserve the original copyright notice, credit the original author, and do not present KVC-BASIC or a derivative as an entirely original project created by you.

See the [LICENSE](LICENSE) file for the complete terms.
