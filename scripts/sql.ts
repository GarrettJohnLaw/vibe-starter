// A small SQL tool for data/app.db.
//
//   npm run db:seed                       load db/sample-data.sql (backs up first)
//   npm run db:examples                   run every lesson in db/practice-queries.sql
//   npm run sql -- "SELECT * FROM notes"  run one query (read-only)
//   npm run sql -- --write "UPDATE ..."   run a query that changes data (backs up first)
import { execFileSync } from 'node:child_process'
import { existsSync, mkdirSync, readFileSync } from 'node:fs'
import { DatabaseSync } from 'node:sqlite'

const DB_FILE = 'data/app.db'
const args = process.argv.slice(2)
const mode = args[0]

function backup() {
  if (existsSync(DB_FILE)) {
    execFileSync(
      process.execPath,
      ['--disable-warning=ExperimentalWarning', 'scripts/backup-db.ts'],
      {
        stdio: 'inherit',
      },
    )
  }
}

function open(readOnly: boolean) {
  if (readOnly && !existsSync(DB_FILE)) {
    console.error(
      'No database yet. Run `npm run dev` or `npm run db:seed` first.',
    )
    process.exit(1)
  }
  mkdirSync('data', { recursive: true })
  const db = new DatabaseSync(DB_FILE, { readOnly })
  db.exec('PRAGMA foreign_keys = ON')
  return db
}

function run(db: DatabaseSync, sql: string) {
  const returnsRows = /^\s*(SELECT|WITH|PRAGMA)\b|\bRETURNING\b/i.test(sql)
  if (returnsRows) {
    const rows = db
      .prepare(sql)
      .all()
      .map((row) => ({ ...row }))
    if (rows.length === 0) console.log('(no rows)')
    else console.table(rows)
  } else {
    const { changes } = db.prepare(sql).run()
    console.log(`(${changes} row${changes === 1 ? '' : 's'} changed)`)
  }
}

// Splits a .sql file into lessons: the comment lines above a query, then the query.
function lessons(file: string) {
  const result: { notes: string[]; sql: string }[] = []
  let notes: string[] = []
  let sql: string[] = []
  for (const line of readFileSync(file, 'utf8').split('\n')) {
    if (sql.length === 0 && line.startsWith('--')) notes.push(line)
    else if (line.trim() || sql.length) sql.push(line)
    if (line.trimEnd().endsWith(';')) {
      result.push({ notes, sql: sql.join('\n').trim() })
      notes = []
      sql = []
    }
  }
  return result
}

try {
  if (mode === 'seed') {
    backup()
    open(false).exec(readFileSync('db/sample-data.sql', 'utf8'))
    console.log('Sample café data loaded: customers, menu_items, orders.')
    console.log('Next: npm run db:examples')
  } else if (mode === 'examples') {
    const db = open(false)
    db.exec('BEGIN') // everything below is undone at the end
    for (const { notes, sql } of lessons('db/practice-queries.sql')) {
      const title = notes.find((n) => /^-- \d+\./.test(n))
      if (!title) continue
      console.log(`\n\x1b[1m${title.slice(3)}\x1b[0m\n${sql}\n`)
      run(db, sql)
    }
    db.exec('ROLLBACK')
  } else {
    const write = args.includes('--write')
    const sql = args.filter((a) => a !== '--write').join(' ')
    if (!sql) {
      console.log('Usage: npm run sql -- "SELECT * FROM customers"')
      process.exit(1)
    }
    if (write) backup()
    run(open(!write), sql)
  }
} catch (error) {
  const message = (error as Error).message
  console.error(`\nSQL error: ${message}`)
  if (/readonly|read-only/i.test(message)) {
    console.error(
      'That query changes data. Add --write to allow it (a backup is made first).',
    )
  }
  if (/no such table/i.test(message)) {
    console.error('Tip: run `npm run db:seed` to create the sample tables.')
  }
  process.exit(1)
}
