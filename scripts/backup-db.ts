// Makes a dated copy of the database in data/backups/. Run: npm run db:backup
// To restore: stop `npm run dev`, then copy a backup over data/app.db.
// (`/undo` only restores code, never data, so back up before risky changes.)
import { existsSync, mkdirSync } from 'node:fs'
import { DatabaseSync } from 'node:sqlite'

const DB_FILE = 'data/app.db'
if (!existsSync(DB_FILE)) {
  console.log('No database yet: nothing to back up.')
  process.exit(0)
}

mkdirSync('data/backups', { recursive: true })
const stamp = new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-')
const target = `data/backups/app-${stamp}.db`

// VACUUM INTO makes a safe, complete copy even while the server is running.
new DatabaseSync(DB_FILE).exec(`VACUUM INTO '${target}'`)
console.log(`Backed up to ${target}`)
