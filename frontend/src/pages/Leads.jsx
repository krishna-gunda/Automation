import { useEffect, useState } from 'react'
import EmptyState from '../components/EmptyState'
import Loading from '../components/Loading'
import PageHeader from '../components/PageHeader'
import { createLead, getFollowUpLeads, getLeads } from '../services/api'

export default function Leads() {
  const [leads, setLeads] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [form, setForm] = useState({ name: '', email: '', company: '' })
  const [followUps, setFollowUps] = useState([])

  async function load() {
    try {
      const [response, followUpResponse] = await Promise.all([getLeads(), getFollowUpLeads()])
      setLeads(response.data)
      setFollowUps(followUpResponse.data)
    } catch {
      setError('Could not load leads.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { load() }, [])

  async function submit(event) {
    event.preventDefault()
    setError('')
    try {
      await createLead({ ...form, status: 'new', priority: 'normal' })
      setForm({ name: '', email: '', company: '' })
      await load()
    } catch {
      setError('Could not create the lead. Check the name and email fields.')
    }
  }

  return (
    <div>
      <PageHeader title="Lead management" description="Create and review leads stored through FastAPI." />
      <form onSubmit={submit} className="mb-6 grid gap-3 rounded-xl border border-slate-200 bg-white p-5 md:grid-cols-4">
        {[
          ['name', 'Name'],
          ['email', 'Email'],
          ['company', 'Company'],
        ].map(([field, label]) => (
          <input key={field} value={form[field]} onChange={(event) => setForm({ ...form, [field]: event.target.value })} required={field !== 'company'} placeholder={label} className="rounded-lg border border-slate-300 px-3 py-2 text-sm" />
        ))}
        <button className="rounded-lg bg-brand-600 px-4 py-2 text-sm font-semibold text-white">Add lead</button>
      </form>
      {loading && <Loading />}
      {error && <p className="mb-4 text-sm text-rose-600">{error}</p>}
      {!loading && followUps.length > 0 && (
        <div className="mb-4 rounded-xl border border-amber-200 bg-amber-50 p-4">
          <p className="font-semibold text-amber-900">{followUps.length} lead(s) need follow-up</p>
          <p className="mt-1 text-sm text-amber-800">Highest score: {followUps[0].name} ({followUps[0].follow_up_score})</p>
        </div>
      )}
      {!loading && (!leads.length
        ? <EmptyState title="No leads" detail="Add a lead to begin follow-up tracking." />
        : leads.map((lead) => (
            <article key={lead.id} className="mb-3 rounded-xl border border-slate-200 bg-white p-5">
              <p className="font-semibold">{lead.name}</p>
              <p className="mt-1 text-sm text-slate-500">{lead.email}{lead.company ? ` · ${lead.company}` : ''}</p>
              <p className="mt-2 text-xs font-semibold uppercase tracking-wide text-slate-500">{lead.status} · {lead.priority}</p>
            </article>
          ))
      )}
    </div>
  )
}
