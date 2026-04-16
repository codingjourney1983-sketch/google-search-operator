# Password Generator

A simple Python password generator you can run locally and upload to GitHub.

## Features
- Generates cryptographically secure random passwords.
- Configurable length (`--length`).
- Optional symbol exclusion (`--no-symbols`).

## Requirements
- Python 3.9+

## Usage
```bash
python3 password_generator.py
```

Generate a 24-character password:
```bash
python3 password_generator.py --length 24
```

Generate a password without symbols:
```bash
python3 password_generator.py --no-symbols
```

## Upload to GitHub
1. Create a new empty repository on GitHub.
2. In this project folder, run:
   ```bash
   git init
   git add .
   git commit -m "Add simple password generator"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```

## License
MIT
