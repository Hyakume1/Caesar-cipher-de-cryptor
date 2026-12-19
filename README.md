This program decrypts Caesar's cipher:
https://en.wikipedia.org/wiki/Caesar_cipher
It will work even if there are no spaces between words or other symbols are used between them.
The program will output all possible combinations, the number of words in the dictionary found in each possible combination, 
and the most likely correct message out of all of them
English is only supported for now

## Requirements

- Python 3.8 or newer
- An internet connection on the first run to download the English dictionary

## Installation

Clone the repository and go into the folder:

```bash
git clone https://github.com/YOUR-USERNAME/ceasars_cypher_decryptor.git
cd ceasars_cypher_decryptor
```

Create a virtual environment and install the dependencies.

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

With the virtual environment active, run:

```bash
python main.py
```

Enter the encrypted message when prompted. For example, `Khoor zruog` (which is "Hello world" shifted by 3) should decode to "Hello world" in the output.

## Running again later

```bash
cd ceasars_cypher_decryptor
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
python main.py
```
