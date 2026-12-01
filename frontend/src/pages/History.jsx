import { useEffect, useState } from 'react'
import EmptyState from '../components/EmptyState'
import Loading from '../components/Loading'
import PageHeader from '../components/PageHeader'
import { getExecutionHistory } from '../services/api'

export default function History() {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    getExecutionHistory().then((response) => setHistory(response.data)).finally(() => setLoading(false))
  }, [])

  return (
    <div>
      <PageHeader title="Execution history" description="Audit records for agent and approval actions." />
      {loading && <Loading />}
      {!loading && (!history.length
        ? <EmptyState title="No execution history" />
        : history.map((item) => (
            <article key={item.id} className="mb-3 rounded-xl border border-slate-200 bg-white p-5">
              <p className="font-semibold">{item.action_type}</p>
              <p className="mt-1 text-sm text-slate-500">{item.status}</p>
              {item.details && <p className="mt-2 text-xs text-slate-500">{item.details}</p>}
            </article>
          ))
      )}
    </div>
  )
}
