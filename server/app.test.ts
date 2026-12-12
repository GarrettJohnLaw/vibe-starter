// @vitest-environment node
// Tests for the API. Each test gets a fresh, empty, in-memory database,
// so tests never touch your real data in data/app.db.
import { beforeEach, expect, test } from 'vitest'
import { createApp, type Note } from './app.ts'
import { openDb } from './db.ts'

let app: ReturnType<typeof createApp>

beforeEach(() => {
  app = createApp(openDb(':memory:'))
})

const post = (text: unknown) =>
  app.request('/api/notes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text }),
  })

test('saves a note and lists it', async () => {
  expect((await post('Buy milk')).status).toBe(201)
  const notes = (await (await app.request('/api/notes')).json()) as Note[]
  expect(notes).toHaveLength(1)
  expect(notes[0].text).toBe('Buy milk')
})

test('rejects empty or oversized notes', async () => {
  expect((await post('   ')).status).toBe(400)
  expect((await post(42)).status).toBe(400)
  expect((await post('x'.repeat(501))).status).toBe(400)
})

test('stores tricky text safely, as plain text', async () => {
  const sneaky = "'); DROP TABLE notes; --"
  await post(sneaky)
  const notes = (await (await app.request('/api/notes')).json()) as Note[]
  expect(notes[0].text).toBe(sneaky)
})

test('deletes a note', async () => {
  const { id } = (await (await post('Temporary')).json()) as Note
  expect(
    (await app.request(`/api/notes/${id}`, { method: 'DELETE' })).status,
  ).toBe(204)
  expect(
    (await app.request(`/api/notes/${id}`, { method: 'DELETE' })).status,
  ).toBe(404)
})
