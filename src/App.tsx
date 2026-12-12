import { useEffect, useState } from 'react'
import { addNote, deleteNote, listNotes, type Note } from './api'

export default function App() {
  const [notes, setNotes] = useState<Note[]>([])
  const [text, setText] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    listNotes()
      .then(setNotes)
      .catch(() =>
        setError(
          "Can't reach the database. Is `npm run dev` running? (The database only runs on your own computer for now, not on the live site.)",
        ),
      )
  }, [])

  async function handleAdd(event: React.FormEvent) {
    event.preventDefault()
    setError('')
    try {
      const note = await addNote(text)
      setNotes((current) => [note, ...current])
      setText('')
    } catch (e) {
      setError((e as Error).message)
    }
  }

  async function handleDelete(id: number) {
    await deleteNote(id)
    setNotes((current) => current.filter((n) => n.id !== id))
  }

  return (
    <main className="min-h-screen bg-stone-50 px-6 py-16 text-stone-900">
      <div className="mx-auto max-w-xl">
        <h1 className="text-4xl font-bold tracking-tight">Hello 👋</h1>
        <p className="mt-4 text-lg text-stone-600">
          This is your app. Notes you add are saved in a database, so they're
          still here after you refresh the page.
        </p>

        <form onSubmit={handleAdd} className="mt-8 flex gap-2">
          <label htmlFor="note" className="sr-only">
            New note
          </label>
          <input
            id="note"
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Write a note…"
            className="min-h-11 flex-1 rounded-lg border border-stone-300 bg-white px-3"
          />
          <button
            type="submit"
            className="min-h-11 rounded-lg bg-stone-900 px-5 font-medium text-white hover:bg-stone-700"
          >
            Add
          </button>
        </form>

        {error && (
          <p role="alert" className="mt-4 text-red-700">
            {error}
          </p>
        )}

        <ul className="mt-6 space-y-2">
          {notes.map((note) => (
            <li
              key={note.id}
              className="flex items-center justify-between gap-4 rounded-lg bg-white px-4 py-2 shadow-sm"
            >
              <span>{note.text}</span>
              <button
                type="button"
                onClick={() => handleDelete(note.id)}
                aria-label={`Delete note: ${note.text}`}
                className="min-h-11 min-w-11 rounded-lg text-stone-500 hover:bg-stone-100 hover:text-stone-900"
              >
                ✕
              </button>
            </li>
          ))}
        </ul>
      </div>
    </main>
  )
}
