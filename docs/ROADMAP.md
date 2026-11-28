# Drock roadmap

Status: agreed plan, 28 November 2026. No code is written yet.

## 1. Goal

Drock is a free, open-source Python library. It makes Leapfrog calculations that classify drillhole intervals.

A user types `pip install drock`. Then the user can:

1. Read a classification diagram from ioGAS or from a simple file.
2. Make fields from automated groups in the data.
3. Draw or change fields on the data in a simple editor.
4. Get the Leapfrog calculations as a text file or as a `.lfcalc` file.
5. Check the results in Python and in a simple viewer before they go into Leapfrog.

### Name

| Use | Name |
|---|---|
| Name in text and documents | Drock |
| Package (what you install) | `pip install drock` |
| Name in Python (what you import) | `import drock` |
| Command in the terminal | `drock` |

There are two ways to use it:

- **Command line**: the user types one command in a terminal. No Python code is necessary.
- **Python library**: the user calls functions from their own scripts.

## 2. Words used

Use these words with these meanings in all code, documents and output files.

| Word | Meaning |
|---|---|
| Field | The area of one class on the plot. |
| Distance (d) | How far the point is from a field, in plot units. It is 0 inside the field. |
| d1, d2 | The smallest distance and the second smallest distance. |
| Margin | d2 minus d1. A small margin means the point is "50/50". |
| Tolerance (tol) | The margin limit. Below this limit, the interval is ambiguous. |
| Automated group | A group of points that the tool finds by itself, because the points are near each other on the plot. |
| Hull | A polygon around a group of points. The tool makes a field from it. |
| Viewer | A window that shows the plot. You can only look. |
| Editor | A window that shows the plot. You can draw, move and delete field corners. |
| Centroid | The centre point of a group or a field. |

## 3. Output columns

| Column | Content |
|---|---|
| `CLASS_1ST` | Class of the nearest field. Always one class. |
| `CLASS_2ND` | Class of the second nearest field. |
| `CLASS_PLOT` | `CLASS_1ST`, or "CLASS_1ST/CLASS_2ND" when MARGIN < tol. Use it to check in 3D. |

## 4. Features

### 4.1 Inputs

| Input | Version | Note |
|---|---|---|
| ioGAS XY diagram (.xml) | 0.1 | The first script already does this. |
| Fields from a simple file (CSV or YAML) | 0.1 | For users without ioGAS. YAML is a simple text format for settings. |
| Data points (CSV) | 0.2 | For the viewer, the editor and the check. |
| ioGAS curved edges | Future | Now curves change to straight lines. We can split a curve into many short lines. |
| Ternary diagrams | Future | A ternary diagram is a triangle plot of three components. |

We do not ship published diagrams. We test with files that the project owner supplies.

### 4.2 Outputs

| Output | Version | Note |
|---|---|---|
| Text file | 0.1 | The user copies each item into Leapfrog by hand. |
| Check report (CSV) | 0.1 | The class of each sample, calculated in Python. |
| `.lfcalc` file | 0.2 | Experimental. It uses Pollywog. Optional extra: `pip install drock[lfcalc]`. |
| Add items to an existing `.lfcalc` | Future | |

### 4.3 Viewer

- It shows the data points and the fields on the plot.
- Each point has the colour of its class.
- The "50/50" points have a special mark.
- When you put the mouse on a point, it shows the hole ID, the depth and the class.

### 4.4 Editor

- It opens with the data points on the plot.
- You can start from an ioGAS diagram, from automated groups, or from an empty plot.
- You draw a field with mouse clicks and give it a class name.
- You can move or delete corners of a field.
- You save the fields to a simple file. The tool makes the calculations from that file.

Recommended technology: a local page in the web browser, opened by Python. It needs no internet. The Bokeh library has tools to draw and edit polygons. Test this in the first prototype.

### 4.5 Automated groups

1. The tool finds groups of points on the plot.
2. The tool draws a hull around each group. That hull becomes a field.
3. The user checks the fields and changes them in the editor.
4. The user gives each field a class name.

Methods to test: k-means, Gaussian mixture and DBSCAN. These are standard methods that find groups of near points. The scikit-learn library has all three.

### 4.6 Checks

- The self-test runs on each calculation set. If it fails, the tool writes no file.
- The self-test checks the class names too, not only the distances.
- A function classifies a CSV of samples in Python, for comparison with Leapfrog.
- Each output file records the tool version, the input file name and the date.

## 5. Research: proximity classification

We will research both meanings.

| Meaning | Example | Possible in a Leapfrog calculation? |
|---|---|---|
| A. Proximity on the plot | The class of an interval is the class of the nearest centroid or group. | Yes. It uses only values from the same row. |
| B. Proximity along the drillhole | A short interval of class X between long intervals of class Y changes to class Y. | Unknown. A calculation can maybe not read the rows above or below. |

Steps for meaning B:

1. Find out if a Leapfrog interval calculation can read other rows.
2. If it cannot, test other methods. For example, calculate the class in Python and import it as a new column.
3. Write down which methods work, and their limits.

## 6. Versions

| Version | Goal | Main tasks |
|---|---|---|
| 0.0 | Project setup | Package structure, disclaimer, `NOTICE`, automatic tests, publish-safety checks (section 8). Move the first script in unchanged. A test makes sure its output stays exactly the same. |
| 0.1 | Core library | Readers, geometry, calculation builder, text writer, command line, better self-test, CSV check. |
| 0.2 | `.lfcalc` and viewer | Pollywog writer (experimental). Test it in Leapfrog with real files. Add the viewer. |
| 0.3 | Editor | Draw and change fields on the data. Save them to a file. |
| 0.4 | Automated groups | Find groups, make hulls, change them in the editor. |
| 0.5 | Proximity research | Do the research in section 5. Add the methods that work. |
| 1.0 | Stable release | Fixed public functions, documentation, examples, release on PyPI. |
| Future | More features | Add items to an existing `.lfcalc`, lithology rules, ternary diagrams, curved edges. |

## 7. Package structure

```
drock/
  model.py        diagram, axis, field, calculation set
  geometry.py     point-in-field test and distance
  readers/        iogas.py, fields.py, data.py
  builders/       classify.py, proximity.py
  groups.py       automated groups and hulls
  writers/        text.py, lfcalc.py
  check.py        self-test and CSV check
  gui/            viewer and editor
  cli.py          command line
tests/  docs/  examples/
```

## 8. Publish safety

The repository is public. Everything that we push is public, and it stays in the history after we delete it.

### 8.1 We never publish

- Real drillhole data, assays or sample tables.
- Company names, project names, deposit names or hole IDs.
- ioGAS diagrams or `.lfcalc` files from real projects.
- Leapfrog projects.
- Passwords, keys, tokens or e-mail addresses.
- Paths from a personal computer.

### 8.2 Checks

1. `.gitignore` blocks data files, except in `tests/fixtures/` and `examples/`.
2. Real files stay in a `private/` folder. Git ignores that folder.
3. Test and example files contain only made-up data.
4. A pre-commit hook stops data files and secrets. A pre-commit hook is a check that runs before each commit.
5. GitHub secret scanning is on.
6. A person reads every change before each push.
7. If something private is pushed by mistake, stop. Do not push more. Remove it from the full history, not only from the last version.

## 9. Disclaimers

### 9.1 Where they go

| Location | Content |
|---|---|
| README (at the top) | The full disclaimer |
| Documentation | The full disclaimer, plus a page on how to check results in Leapfrog |
| Command line | One short line each time the tool runs |
| Text output file | A short disclaimer in the header |
| `.lfcalc` output | A disclaimer item, if Pollywog lets us add one. Test this. |
| `NOTICE` file | Trademarks and third-party licences |

### 9.2 Draft text

> **Disclaimer**
>
> Drock is an independent open-source project. Seequent or Bentley Systems did not make it. They do not support, approve or sponsor it.
>
> Leapfrog, Leapfrog Geo and ioGAS are trademarks of their owners. We use these names only to say which software the tool works with.
>
> The `.lfcalc` format is not public. Drock writes it through Pollywog, which is a separate open-source library. Leapfrog updates can break this function at any time.
>
> This software has no warranty (see LICENSE). You must check all results before you use them. A qualified geologist must approve any result that is used in resource models or public reports.
>
> Back up your Leapfrog project before you import a generated file. Do tests in a copy of the project first.

### 9.3 Other legal points

- Do not put "Leapfrog" or "ioGAS" in the package name or a logo.
- Read the Leapfrog end-user licence about other programs that read or write its files. Get legal advice if you are not sure.

## 10. Third-party tools

| Tool | Use | Licence |
|---|---|---|
| Pollywog (`lf-pollywog`, 0.2.3 on 28 Nov 2026) | Read and write `.lfcalc` | MIT |
| Bokeh (to test) | Viewer and editor | BSD-3 |
| scikit-learn (to test) | Automated groups | BSD-3 |

Pollywog links: https://github.com/endarthur/pollywog and https://pypi.org/project/lf-pollywog/
