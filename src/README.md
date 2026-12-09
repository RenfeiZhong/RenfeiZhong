# Banner source

`gen.py` writes the two animated SVGs the profile README shows:

- `assets/banner.svg`: the night-sky header with the two lines of lettering
- `assets/stats.svg`: the panel of numbers under the badges

```sh
cd src && python3 gen.py
```

`bg-banner.jpg` and `bg-panel.jpg` are the background crops; they are embedded
into the SVGs as base64 because GitHub serves README images with no access to
other files. To change the wording or the numbers, edit the strings in `gen.py`
and run it again.
