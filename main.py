import pathlib
pathlib.Path('/output').mkdir(parents=True, exist_ok=True)
pathlib.Path('/output/entry.txt').write_text(pathlib.Path(__file__).with_name('entry.txt').read_text())
