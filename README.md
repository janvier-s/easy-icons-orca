# Easy Icons for Orca

288 crisp, colorful vector file and folder icons for [Orca](https://www.onorca.dev), tuned for sharp legibility at 16px on both dark and light themes.

![Easy Icons for Orca](images/cover.png)

## Two Themes Included

Orca caps each icon theme at 512 mappings. This plugin ships **two complete themes** sharing all 288 standalone SVG icons so you can switch anytime in **Settings -> Appearance -> Icon Theme**:

| Theme | Focus | Extensions | Exact Filenames | Folders (Closed + Open) |
|---|---|---:|---:|---:|
| **Easy Icons** | Everyday development, project configs, and AI agent files | 307 | 152 | 50 |
| **Easy Icons Extra** | Extended language and file-format coverage | 361 | 98 | 50 |

![Easy Icons vs Easy Icons Extra](images/screenshot-variants.png)

## Highlights

- **Mainstream and modern languages:** TypeScript, JavaScript, Rust, Python, Go, C/C++, C#, Swift, Kotlin, Scala, Zig, Gleam, Odin, Nim, Crystal, Dart, Haskell, OCaml, Elixir, Elm, PureScript, Solidity, WebAssembly, CUDA, GLSL/HLSL/WGSL, and more.
- **Cutting-edge and niche languages:** Blood (`.blood`), Rattle (`.rt`), Roc (`.roc`), Mojo (`.mojo`), MoonBit (`.mbt`), Koka (`.kk`), Lean, Agda, Idris, Janet, Hy, and Nushell.
- **AI coding workflows:** Dedicated icons for `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `SKILL.md`, `copilot-instructions.md`, and `.cursorrules`.
- **Research, publishing, and diagrams:** Typst, LaTeX, BibTeX, Quarto, R Markdown, USFM, GABC, EPUB, PDF, Word, Excel, PowerPoint, OpenDocument, Mermaid, PlantUML, BPMN, Draw.io, Excalidraw, and BIRT (`.rptdesign`).
- **Infrastructure, data, and tooling:** Docker, Terraform, HCL, Nix, Pkl, OpenAPI, Swagger, GraphQL, Prisma, Protobuf, ONNX, PyTorch, Oxc, Biome, PostCSS, Vite, Vitest, Makefile, CMake, Justfile, and Taskfile.
- **21 named project folders** (closed and open states): `src`, `components`, `api`, `config`, `docs`, `tests`, `scripts`, `lib`, `utils`, `packages`, `dist`, `public`, `assets`, `images`, `node_modules`, `.github`, `.vscode`, and more.
- **Data-only plugin:** Pure SVG and JSON (`execution: "data"`). Zero code execution and no extra permissions.

## Dark and Light Mode

![Dark mode showcase](images/screenshot-dark.png)

![Light mode showcase](images/screenshot-light.png)

## Complete Icon Catalog

![Complete catalog of all 288 icons](images/screenshot-catalog.png)

## Installation

### From Orca Marketplace

Search for **Easy Icons** in **Settings -> Plugins**, or install via the Orca CLI:

```sh
orca plugin install janvier-s/easy-icons-orca
```

Then select **Easy Icons** or **Easy Icons Extra** in **Settings -> Appearance -> Icon Theme**.

## Rebuilding from Source

All 288 source SVGs and mappings live in `custom/`. Rebuild `icons/`, `theme.json`, and `extensions.json` with:

```sh
python3 -I build.py
orca plugin validate .
```

## License and Attribution

Released under the [MIT License](LICENSE). All 288 icons are standalone original artwork or adapted from openly licensed sets (Simple Icons CC0, Material Icon Theme MIT, Devicon MIT, Lucide ISC, vscode-icons MIT, and Roc UPL 1.0). Full per-icon credits and license texts are in [custom/SOURCES.md](custom/SOURCES.md).
