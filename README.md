# Abaculus

A calculator written entirely in Python, with both a command-line and a graphical interface.

*Abaculus* is the Latin word for a small counting board, an ancestor of the abacus. This project is its modern, pure-Python descendant.

## Features

- Basic arithmetic: addition, subtraction, multiplication, division, modulo
- Exponents and parentheses
- Correct operator precedence
- Clear error messages (for example, division by zero or invalid input)
- Two ways to use it: a command-line interface and a Tkinter GUI
- No third-party dependencies, only the Python standard library

## Requirements

- Python 3.8 or newer
- Tkinter, for the GUI only. It is included with Python on Windows and macOS. On Linux you may need to install it:
  - Arch: `sudo pacman -S tk`
  - Debian/Ubuntu: `sudo apt install python3-tk`
  - Fedora: `sudo dnf install python3-tkinter`

## Installation

```bash
git clone https://github.com/Silver-Fox/Abaculus.git
cd Abaculus
```

## Usage

### Command line

```bash
python main.py
```

Example session (type `quit` to exit):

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

### Graphical interface

```bash
python gui.py
```

Click the buttons or type on your keyboard. Press Enter to calculate and Escape to clear. Errors appear in red under the display.

(On some systems the command is `python3` instead of `python`.)

## Project Structure

```
Abaculus/
├── calculator.py    # Calculation logic (shared by both interfaces)
├── main.py          # Command-line interface
├── gui.py           # Tkinter graphical interface
├── tests/           # Unit tests
│   └── test_calculator.py
├── LICENSE
└── README.md
```

## Running Tests

```bash
python -m unittest -v
```

## Roadmap

- [x] Graphical interface
- [ ] Calculation history
- [ ] Support for more functions (square root, trigonometry)

## Contributing

Suggestions and pull requests are welcome. To contribute:

1. Fork the repository
2. Create a branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my feature"`)
4. Push the branch (`git push origin feature/my-feature`)
5. Open a pull request

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
