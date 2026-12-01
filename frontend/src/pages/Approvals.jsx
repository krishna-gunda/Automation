import { useEffect, useState } from 'react'
import EmptyState from '../components/EmptyState'
import Loading from '../components/Loading'
import PageHeader from '../components/PageHeader'
import { decideApproval, executeApproval, getApprovals } from '../services/api'

export default function Approvals() {
  const [approvals, setApprovals] = useState([])
  const [loading, setLoading] = useState(true)
  const [message, setMessage] = useState('')

  async function load() {
    try {
      const response = await getApprovals()
      setApprovals(response.data)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { load() }, [])

  async function decide(id, decision) {
    await decideApproval(id, { decision, reason: `${decision} from approval centre` })
    setMessage(`Request ${decision}.`)
    await load()
  }

  async function execute(id) {
    const response = await executeApproval(id)
    setMessage(response.data.details)
  }

  return (
    <div>
      <PageHeader title="Approval centre" description="Consequential actions require explicit approval." />
      {message && <p className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-700">{message}</p>}
      {loading && <Loading />}
      {!loading && (!approvals.length
        ? <EmptyState title="No approval requests" />
        : approvals.map((approval) => (
            <article key={approval.id} className="mb-3 rounded-xl border border-slate-200 bg-white p-5">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div>
                  <p className="font-semibold">{approval.action_type}</p>
                  <p className="mt-1 text-xs uppercase tracking-wide text-slate-500">{approval.status}</p>
                </div>
                {approval.status === 'pending' && (
                  <div className="flex gap-2">
                    <button onClick={() => decide(approval.id, 'approved')} className="rounded-lg bg-emerald-600 px-3 py-2 text-xs font-semibold text-white">Approve</button>
                    <button onClick={() => decide(approval.id, 'rejected')} className="rounded-lg border border-rose-300 px-3 py-2 text-xs font-semibold text-rose-700">Reject</button>
                  </div>
                )}
                {approval.status === 'approved' && (
                  <button onClick={() => execute(approval.id)} className="rounded-lg bg-brand-600 px-3 py-2 text-xs font-semibold text-white">Run mock execution</button>
                )}
              </div>
              <pre className="mt-3 overflow-auto rounded-lg bg-slate-950 p-3 text-xs text-slate-100">{approval.payload}</pre>
            </article>
          ))
      )}
    </div>
  )
}
