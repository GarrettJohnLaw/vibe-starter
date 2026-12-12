// Starts the API server on http://localhost:3001 (`npm run dev` does this for you).
// The web page reaches it through /api thanks to the proxy in vite.config.ts.
import { serve } from '@hono/node-server'
import { createApp } from './app.ts'
import { openDb } from './db.ts'

const DB_FILE = 'data/app.db'
const PORT = 3001

const app = createApp(openDb(DB_FILE))

serve({ fetch: app.fetch, port: PORT }, () => {
  console.log(`API ready on http://localhost:${PORT} (database: ${DB_FILE})`)
})
