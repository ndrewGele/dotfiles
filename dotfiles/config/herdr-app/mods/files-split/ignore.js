// Entries the Files panel should hide.
//
// One pattern per string, matched against the entry's *name* (not its path),
// case-insensitively. `*` matches any run of characters except `/`, `?` matches
// exactly one. Both files and folders are matched, so "node_modules" hides the
// folder and everything under it.
//
// Saving this file reloads the panel right away, so you can add a pattern and
// see it disappear without restarting anything.
//
// Start minimal and add what actually clutters your folders:

export default [
  ".DS_Store",

  // Examples — uncomment what you want:
  // "._*",            // macOS AppleDouble sidecar files
  // "__pycache__",
  // "*.pyc",
  // ".Rproj.user",
  // ".Rhistory",
  // ".RData",
  // ".ipynb_checkpoints",
  // "node_modules",
  // ".venv",
];
