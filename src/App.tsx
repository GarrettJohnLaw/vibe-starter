import { useState } from 'react'

export default function App() {
  const [count, setCount] = useState(0)

  return (
    <main className="min-h-screen bg-stone-50 px-6 py-16 text-stone-900">
      <div className="mx-auto max-w-xl">
        <h1 className="text-4xl font-bold tracking-tight">Hello 👋</h1>
        <p className="mt-4 text-lg text-stone-600">
          This is your app. Ask your AI to change this page into whatever you
          want to build.
        </p>
        <button
          type="button"
          onClick={() => setCount((c) => c + 1)}
          className="mt-8 min-h-11 rounded-lg bg-stone-900 px-5 py-2 font-medium text-white hover:bg-stone-700"
        >
          Clicked {count} {count === 1 ? 'time' : 'times'}
        </button>
      </div>
    </main>
  )
}
