// How the web page talks to the server. Each function sends one request to /api.
export type Note = { id: number; text: string; created_at: string }

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    ...init,
    headers: { 'Content-Type': 'application/json', ...init?.headers },
  })
  if (!res.ok) {
    const body = await res.json().catch(() => ({}))
    throw new Error(body.error ?? `Request failed (${res.status})`)
  }
  return (res.status === 204 ? undefined : await res.json()) as T
}

export const listNotes = () => request<Note[]>('/api/notes')

export const addNote = (text: string) =>
  request<Note>('/api/notes', {
    method: 'POST',
    body: JSON.stringify({ text }),
  })

export const deleteNote = (id: number) =>
  request<void>(`/api/notes/${id}`, { method: 'DELETE' })
