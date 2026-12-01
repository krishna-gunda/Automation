import { useEffect, useState } from 'react'
import PageHeader from '../components/PageHeader'
import { getApprovals, getLeads, getMeetings, getTasks } from '../services/api'

export default function Dashboard() {
  const [counts, setCounts] = useState({})
  const [error, setError] = useState('')

  useEffect(() => {
    Promise.all([getLeads(), getMeetings(), getApprovals(), getTasks()])
      .then(([leads, meetings, approvals, tasks]) => setCounts({
        leads: leads.data.length,
        meetings: meetings.data.length,
        approvals: approvals.data.filter((item) => item.status === 'pending').length,
        tasks: tasks.data.filter((item) => item.status !== 'completed').length,
      }))
      .catch(() => setError('Start the FastAPI backend to load dashboard data.'))
  }, [])

  const cards = [
    ['Unread emails', 'Mock Gmail adapter', 'info'],
    ['Leads', counts.leads ?? '—', 'business'],
    ['Meetings', counts.meetings ?? '—', 'calendar'],
    ['Open approvals', counts.approvals ?? '—', 'approval'],
  ]

  return (
    <div>
      <PageHeader title="Main dashboard" description="A local overview of your business operations." />
      {error && <div className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-3 text-sm text-rose-700">{error}</div>}
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {cards.map(([title, value]) => (
          <article key={title} className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
            <p className="text-sm text-slate-500">{title}</p>
            <p className="mt-3 text-3xl font-bold">{value}</p>
          </article>
        ))}
      </div>
    </div>
  )
}
