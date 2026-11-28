# Working on Foerster

Run Foerster's tests from the `heine-kits` repository root:

```sh
python3 -m unittest discover -s wip/foerster/tests -v
```

The tests require Python 3 and a compatible `heine` executable on `PATH`. To
use a particular build, set `HEINE_BIN` to its path:

```sh
HEINE_BIN=/path/to/heine python3 -m unittest discover -s wip/foerster/tests -v
```

The site test builds a temporary copy and checks Foerster's note links and
labels. The ID tests check the generated alphabet and collision handling.
