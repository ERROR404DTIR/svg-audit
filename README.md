# svg-audit

![Banner](assets/banner.svg)

Audit local SVG files for accessible names, scalable viewBox metadata and external references.

## Run
```bash
python3 main.py ./assets
```
Python 3.9+, standard library only. This is a focused preflight check, not a complete WCAG conformance test.

## Tests
```bash
python3 -m unittest discover -s tests -v
```

MIT License.