import { useEffect, useState } from 'react'
import PageHeader from '../components/PageHeader'
import { getIntegrations } from '../services/api'

export default function Settings() {
  const [integrations, setIntegrations] = useState([])
  const [error, setError] = useState('')

  useEffect(() => {
    getIntegrations().then((response) => setIntegrations(response.data)).catch(() => setError('Could not load integration settings.'))
  }, [])

  return (
    <div>
      <PageHeader title="Settings and integrations" description="OAuth authentication is intentionally disabled." />
      {error && <p className="text-sm text-rose-600">{error}</p>}
      {[
        ['Gmail', 'Mock adapter', false],
        ['Google Calendar', 'Mock adapter', false],
        ['n8n', 'Workflow templates inactive', false],
        ['OpenAI', 'Not configured in this phase', false],
      ].map(([name, state]) => (
        <article key={name} className="mb-3 flex items-center justify-between rounded-xl border border-slate-200 bg-white p-5">
          <div>
            <p className="font-semibold">{name}</p>
            <p className="mt-1 text-sm text-slate-500">{state}</p>
          </div>
          <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-600">Disabled</span>
        </article>
      ))}
      {integrations.map((integration) => (
        <article key={integration.id} className="mb-3 rounded-xl border border-slate-200 bg-white p-5">
          <p className="font-semibold">{integration.provider}</p>
          <p className="mt-1 text-sm text-slate-500">{integration.is_enabled ? 'Enabled' : 'Disabled'}</p>
        </article>
      ))}
    </div>
  )
}
