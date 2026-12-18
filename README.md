# LinkVault

A command-line bookmark manager that saves links in a local JSON file. It uses the Python standard library, so there is nothing else to install.

## Try it

Run these commands from the project folder:

```sh
python main.py add https://docs.python.org/3/ "Python docs"
python main.py search python
python main.py list
```

On a fresh vault the search displays ID `1`, category `coding`, and the saved title and URL. Run `python main.py remove 1` to remove it by ID.

## How it works

Search matches text in the title, URL or category. Category labels come from keywords in the title and URL, not from reading the page. Duplicate checking normalizes the host and removes fragments and trailing slashes, while keeping query parameters.

Bookmarks are stored in `local/links.json`, which is excluded from Git. This is a local plaintext bookmark list, not a password manager or sync service. Avoid saving URLs that contain private tokens.

## Tests

```sh
python -m unittest discover -s tests
```
