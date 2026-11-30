# Abaculus

A calculator written entirely in Python.

*Abaculus* is the Latin word for a small counting board, an ancestor of the abacus. This project is its modern, pure-Python descendant.

## Features

- Basic arithmetic: addition, subtraction, multiplication, division
- Exponents and parentheses
- Correct operator precedence
- Clear error messages (for example, division by zero or invalid input)
- No third-party dependencies, only the Python standard library

## Requirements

- Python 3.8 or newer

## Installation

```bash
git clone https://github.com/Silver-Fox/Abaculus.git
cd Abaculus
```

## Usage

```bash
python main.py
```

Example session:

```
> 2 + 3 * 4
14
> (2 + 3) * 4
20
> 2 ** 10
1024
> 10 / 0
Error: division by zero
```

## Project Structure

```
Abaculus/
├── main.py          # Entry point
├── calculator.py    # Calculation logic
├── tests/           # Unit tests
└── README.md
```

## Running Tests

```bash
python -m unittest
```

## Roadmap

- [ ] Calculation history
- [ ] Support for more functions (square root, trigonometry)
- [ ] Graphical interface

## Contributing

Suggestions and pull requests are welcome. To contribute:

1. Fork the repository
2. Create a branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my feature"`)
4. Push the branch (`git push origin feature/my-feature`)
5. Open a pull request

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
