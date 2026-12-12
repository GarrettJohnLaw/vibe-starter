// The database. SQLite keeps everything in one file: data/app.db.
//
// To add a table: add another `CREATE TABLE IF NOT EXISTS` below. To change an
// existing table, ADD a column (ALTER TABLE ... ADD COLUMN) — never drop or
// rename one, or existing data is lost. Back up first: `npm run db:backup`.
import { mkdirSync } from 'node:fs'
import { dirname } from 'node:path'
import { DatabaseSync } from 'node:sqlite'

export type Db = DatabaseSync

export function openDb(file: string): Db {
  if (file !== ':memory:') mkdirSync(dirname(file), { recursive: true })
  const db = new DatabaseSync(file)
  db.exec('PRAGMA foreign_keys = ON')
  db.exec(`
    CREATE TABLE IF NOT EXISTS notes (
      id         INTEGER PRIMARY KEY AUTOINCREMENT,
      text       TEXT    NOT NULL,
      created_at TEXT    NOT NULL DEFAULT (datetime('now'))
    );
  `)
  return db
}
