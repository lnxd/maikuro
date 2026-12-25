# Maikuro

This repo is reconstructed from the source code of a voice and text assistant I wrote in high school, while I was teaching myself Python 2. Some parts, like passwords and other people's code, were removed or replaced. I started working on it in 2009, and abandoned it in 2013.

The project began on Windows and moved to Linux in April 2012. It used AIML for general replies and matched its own commands for things like the time, date, weather and IP address. Later versions added a socket server and client, a separate session for each user and British and American spelling conversion, and moved speech output to pyttsx. The "encryption" between the client and server is only reversible scrambling and was never secure.

## Running it

It won't run anymore. But if someone was really interested in trying, they would need:

- Python 2.7
- `PyAIML` by Cort Stratton, and an AIML set
- `pyttsx` by Peter Parente and the `IVONA Brian` voice
- `speech` by Michael Gundlach, and `pyTTS`, `WConio`, `config` and `feedparser`
- `espeak`, `paplay`, `rec` and `sox` for the Linux versions
- User profiles (`users/<number>.csv`) and settings (`pycfg.ini`)

The weather, IP address, search and speech recognition services it used have changed or shut down since.

## Credits

The British and American word lists in `dict_parse.py` are adapted from Wikipedia's [List of spelling variants](https://en.wikipedia.org/w/index.php?title=Wikipedia:List_of_spelling_variants&oldid=557379953) by Wikipedia contributors, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), with some entries changed or removed. The lists stay under that licence.

The MIT licence only covers my own code.

I also had a substantial amount of help from users on python-forum.org, the records of this are currently lost to time.