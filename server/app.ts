// The API: the "waiter" that carries requests from the web page to the database.
// Every route starts with /api. The page calls these with fetch('/api/...').
//
// Safety rules (see AGENTS.md):
// - Always use `?` placeholders in SQL. Never paste user input into a SQL string.
// - Never trust what the browser sends. Check every field before using it.
import { Hono } from 'hono'
import type { Db } from './db.ts'

export type Note = { id: number; text: string; created_at: string }

const MAX_NOTE_LENGTH = 500

export function createApp(db: Db) {
  const app = new Hono()

  app.get('/api/notes', (c) => {
    const notes = db
      .prepare('SELECT id, text, created_at FROM notes ORDER BY id DESC')
      .all() as Note[]
    return c.json(notes)
  })

  app.post('/api/notes', async (c) => {
    const body = (await c.req.json().catch(() => null)) as {
      text?: unknown
    } | null
    const text = typeof body?.text === 'string' ? body.text.trim() : ''
    if (!text) return c.json({ error: 'Note text is required.' }, 400)
    if (text.length > MAX_NOTE_LENGTH) {
      return c.json(
        { error: `Keep notes under ${MAX_NOTE_LENGTH} characters.` },
        400,
      )
    }
    const note = db
      .prepare(
        'INSERT INTO notes (text) VALUES (?) RETURNING id, text, created_at',
      )
      .get(text) as Note
    return c.json(note, 201)
  })

  app.delete('/api/notes/:id', (c) => {
    const id = Number(c.req.param('id'))
    if (!Number.isInteger(id)) return c.json({ error: 'Bad note id.' }, 400)
    const { changes } = db.prepare('DELETE FROM notes WHERE id = ?').run(id)
    if (changes === 0) return c.json({ error: 'Note not found.' }, 404)
    return c.body(null, 204)
  })

  return app
}
