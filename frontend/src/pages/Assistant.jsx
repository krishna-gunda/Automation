import { useState } from 'react'
import PageHeader from '../components/PageHeader'
import { chatWithAgent } from '../services/api'

export default function Assistant() {
  const [message, setMessage] = useState('')
  const [result, setResult] = useState(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')

  async function submit(event) {
    event.preventDefault()
    setBusy(true)
    setError('')
    try {
      const response = await chatWithAgent(message)
      setResult(response.data)
    } catch {
      setError('The assistant could not connect to the backend.')
    } finally {
      setBusy(false)
    }
  }

  return (
    <div>
      <PageHeader title="AI Assistant" description="Mock-first intent routing with approval boundaries." />
      <form onSubmit={submit} className="rounded-xl border border-slate-200 bg-white p-5">
        <textarea
          value={message}
          onChange={(event) => setMessage(event.target.value)}
          placeholder="Try: Show my important unread emails"
          className="min-h-28 w-full rounded-lg border border-slate-300 p-3 outline-none focus:border-brand-500"
          required
        />
        <button disabled={busy} className="mt-3 rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white disabled:opacity-50">
          {busy ? 'Processing...' : 'Send request'}
        </button>
      </form>
      {error && <p className="mt-4 text-sm text-rose-600">{error}</p>}
      {result && (
        <article className="mt-4 rounded-xl border border-slate-200 bg-white p-5">
          <p className="text-sm font-semibold">Intent: {result.intent}</p>
          <p className="mt-2 text-sm text-slate-600">{result.response}</p>
          {result.approval_required && <p className="mt-3 rounded-lg bg-amber-50 p-3 text-sm text-amber-800">Approval required: no external action was performed.</p>}
          <pre className="mt-3 overflow-auto rounded-lg bg-slate-950 p-4 text-xs text-slate-100">{JSON.stringify(result.read_only_result || result.approval, null, 2)}</pre>
        </article>
      )}
    </div>
  )
}
