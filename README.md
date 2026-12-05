\# Meowdoku Solver



A Python-based solver for \*\*Meowdoku: Brain Puzzle Games\*\*, developed by Oakever Games.



\## About



Meowdoku is a logic puzzle in which cats must be placed on a grid while satisfying several constraints:



\- Each row must contain exactly one cat.

\- Each column must contain exactly one cat.

\- Each colored region must contain exactly one cat.

\- Cats cannot touch each other, including diagonally.



This project automates the solving process using constraint propagation and backtracking.



\## Algorithm



The solver combines two approaches:



\- \*\*Constraint Propagation:\*\* Eliminates cells that cannot contain a cat based on the current placements and puzzle constraints.

\- \*\*Backtracking:\*\* Explores the remaining possibilities when logical deductions are insufficient, undoing placements that lead to contradictions.



\## Requirements



\- Python 3.9 or later

\- \[keyboard](https://pypi.org/project/keyboard/)

\- \[PyAutoGUI](https://pypi.org/project/PyAutoGUI/)

\- \[Pillow](https://pypi.org/project/Pillow/)



Install the required dependencies using:



```bash

pip install -r requirements.txt

```



\## Usage



Run the solver using:



```bash

python main.py

```



\## Disclaimer



This is an independent, fan-made project and is not affiliated with, endorsed by, or sponsored by Oakever Games.

