# Password Generator Dashboard

<p align="center">
  <img src="docs/screenshot.png" alt="Password Generator dashboard generating a memorable passphrase" width="560">
</p>

A small [Streamlit](https://streamlit.io) app for generating passwords with three strategies. It is a front end for the generator classes in `src/password_generators.py`.

- **PIN** – digits only, 4–32 characters
- **Random password** – letters, with optional digits and symbols
- **Memorable passphrase** – random English words (NLTK corpus) with a custom separator and optional capitalisation

All randomness comes from Python's [`secrets`](https://docs.python.org/3/library/secrets.html) module, which is designed for security-sensitive values.

## Run it

```bash
git clone https://github.com/Ehsan-Ghoreishi/password-generator-dashboard.git
cd password-generator-dashboard
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run src/dashboard.py
```

The NLTK word list is downloaded automatically the first time the memorable generator is used.

## Test it

```bash
pip install -r requirements-dev.txt
pytest
```

## Structure

```
src/
  dashboard.py            # Streamlit UI
  password_generators.py  # PasswordGenerator ABC + 3 implementations
tests/                    # pytest suite
docs/screenshot.png       # README image
```

## License

MIT – see [LICENSE](LICENSE).
