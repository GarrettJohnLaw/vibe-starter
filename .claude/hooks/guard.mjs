// Safety net: blocks shell commands that can destroy work or leak secrets.
// Claude Code runs this before every shell command. Exit code 2 = blocked,
// and the message is shown to the AI so it can pick a safer approach.
let input = ''
for await (const chunk of process.stdin) input += chunk
const cmd = JSON.parse(input).tool_input?.command ?? ''

const rules = [
  [
    /\brm\s+(-[a-zA-Z]*[rRf][a-zA-Z]*\s+)+/,
    'Deleting files with rm -r / -f is blocked. Use git to undo instead.',
  ],
  [
    /\bgit\s+push\b.*(--force|\s-f\b|\s\+\S)/,
    'Force-pushing rewrites history and can lose work.',
  ],
  [
    /\bgit\s+(reset\s+--hard|clean\s+-[a-zA-Z]*f|checkout\s+(--\s+)?\.(\s|$))/,
    'This throws away uncommitted work. Commit or `git stash` first.',
  ],
  [
    /(^|[\s/'"])\.git(\/|\s|$)/,
    'Touching the .git folder directly is blocked.',
  ],
  [
    /(^|[\s/'"<>=])\.env(\.(?!example\b)\w+)?(\s|$|['"])/,
    '.env holds secrets. The AI may not read or change it; edit it yourself.',
  ],
  [/--no-verify\b/, 'Skipping safety checks is blocked.'],
  [/\bsudo\b/, 'Admin (sudo) commands are blocked.'],
  [
    /\b(curl|wget)\b.*\|\s*(ba|z)?sh\b/,
    'Piping a download into the shell is blocked.',
  ],
  [/\bnpm\s+publish\b/, 'Publishing to npm is blocked.'],
  [
    /\bpip3?\s+install\b/,
    'Use `uv add <package>` in data-science/ so the package is recorded.',
  ],
  // Database: data isn't in git, so /undo can't bring it back.
  [
    /\brm\b[^|;&]*(\.db\b|\bdata\b)/,
    'Deleting the database is blocked. Run `npm run db:backup`, then ask the person.',
  ],
  [
    /\bDROP\s+(TABLE|DATABASE)\b/i,
    'DROP TABLE deletes a whole table and its data. Ask the person first.',
  ],
  [
    /\bDELETE\s+FROM\s+\w+\s*(["';]|$)/i,
    'DELETE without WHERE removes every row. Add a WHERE clause.',
  ],
  [
    /\bUPDATE\s+\w+\s+SET\b(?![^"';]*\bWHERE\b)/i,
    'UPDATE without WHERE changes every row. Add a WHERE clause.',
  ],
]

for (const [pattern, reason] of rules) {
  if (pattern.test(cmd)) {
    console.error(`Blocked by project safety rules: ${reason}`)
    process.exit(2)
  }
}
