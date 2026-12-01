import { useEffect, useState } from 'react'
import EmptyState from '../components/EmptyState'
import Loading from '../components/Loading'
import PageHeader from '../components/PageHeader'
import { getEmails } from '../services/api'

export default function Emails() {
  const [emails, setEmails] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    getEmails()
      .then((response) => setEmails(response.data.emails || []))
      .catch(() => setError('Could not load the mock Gmail inbox.'))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div>
      <PageHeader title="Email management" description="Mock Gmail inbox. No real account is accessed." />
      {loading && <Loading />}
      {error && <p className="text-sm text-rose-600">{error}</p>}
      {!loading && !error && (!emails.length
        ? <EmptyState title="No unread emails" detail="The mock Gmail adapter returned an empty inbox." />
        : emails.map((email) => (
            <article key={email.id} className="mb-3 rounded-xl border border-slate-200 bg-white p-5">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <h3 className="font-semibold">{email.subject}</h3>
                  <p className="mt-1 text-sm text-slate-500">{email.sender}</p>
                </div>
                <span className="rounded-full bg-amber-50 px-2 py-1 text-xs font-semibold text-amber-700">{email.category}</span>
              </div>
              <p className="mt-3 text-sm text-slate-600">{email.summary}</p>
            </article>
          ))
      )}
    </div>
  )
}
