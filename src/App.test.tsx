import { fireEvent, render, screen } from '@testing-library/react'
import { afterEach, expect, test, vi } from 'vitest'
import App from './App'

// Pretend to be the server, so this test doesn't need a real database.
function fakeServer() {
  const notes = [{ id: 1, text: 'First note', created_at: '2026-01-01' }]
  vi.stubGlobal(
    'fetch',
    vi.fn(async (_url: string, init?: RequestInit) => {
      if (init?.method === 'POST') {
        const { text } = JSON.parse(init.body as string)
        return Response.json(
          { id: 2, text, created_at: '2026-01-02' },
          { status: 201 },
        )
      }
      return Response.json(notes)
    }),
  )
}

afterEach(() => vi.unstubAllGlobals())

test('shows saved notes and adds a new one', async () => {
  fakeServer()
  render(<App />)
  expect(await screen.findByText('First note')).toBeInTheDocument()

  fireEvent.change(screen.getByLabelText('New note'), {
    target: { value: 'Second note' },
  })
  fireEvent.click(screen.getByRole('button', { name: 'Add' }))
  expect(await screen.findByText('Second note')).toBeInTheDocument()
})

test('explains when the server is not running', async () => {
  vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('offline')))
  render(<App />)
  expect(await screen.findByRole('alert')).toHaveTextContent(
    "Can't reach the database",
  )
})
