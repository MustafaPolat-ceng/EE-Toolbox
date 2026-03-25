# ⚡ EE-Toolbox: Electrical Engineering CLI Simulator

**EE-Toolbox** is a comprehensive, command-line based (CLI) circuit analysis simulator built entirely with Python. 

As a first-year Computer Engineering student, I developed this tool to bridge the gap between software engineering and theoretical electrical circuit analysis. It's designed to be a modular "Swiss Army Knife" for engineering students to verify their calculations quickly and accurately.

## 🚀 Features

The toolbox currently includes 7 interactive modules:

1. **Ohm's Law Calculator:** Dynamic calculation of Voltage (V), Current (I), and Resistance (R).
2. **Equivalent Resistance Solver:** Intelligent grouping and calculation for complex Series and Parallel resistor combinations using dynamic data structures (Dictionaries).
3. **Thevenin's Theorem Solver:** Computes Load Current and Voltage using Thevenin Equivalent circuits.
4. **Norton's Theorem Solver:** Computes Load Current and Voltage using Norton Equivalent circuits.
5. **Wheatstone Bridge Analyzer:** Checks for bridge balance and provides smart engineering suggestions (Series/Parallel addition values) to balance an unbalanced bridge.
6. **Superposition Calculator:** Calculates the net effect (Current/Voltage) of multiple independent sources in a circuit.
7. **Star-Delta (Y-Δ) Transformer:** Seamless conversion between Star and Delta resistor networks.

## 🧠 Technical Highlights
* **Zero Dependencies:** Built entirely using Python's standard libraries. No external packages (like NumPy or Pandas) are required. Extremely lightweight.
* **Idiot-Proof Input Handling:** Custom helper functions (`try-except` blocks) are implemented to prevent crashes from empty inputs, strings, or invalid characters.
* **State Management:** Continuous `while` loops allow users to seamlessly navigate between modules without restarting the application.

## 💻 How to Run

1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/MustafaPolat-ceng/EE-Toolbox.git
   
