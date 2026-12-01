import PageHeader from '../components/PageHeader'
import { useEffect, useState } from 'react'
import { getDailyReport } from '../services/api'

export default function Reports() {
  const [report, setReport] = useState(null)
  useEffect(() => {
    getDailyReport().then((response) => setReport(response.data)).catch(() => setReport(null))
  }, [])

  const values = report ? [
    ['Important emails', report.important_emails],
    ['Pending enquiries', report.pending_customer_enquiries],
    ['Meetings scheduled', report.meetings_scheduled],
    ['Leads needing follow-up', report.leads_needing_follow_up],
    ['Pending tasks', report.pending_tasks],
    ['Completed activities', report.completed_automation_activities],
  ] : [
    ['Important emails', '—'],
    ['Pending enquiries', '—'],
    ['Meetings scheduled', '—'],
    ['Leads needing follow-up', '—'],
    ['Pending tasks', '—'],
    ['Completed activities', '—'],
  ]
  return (
    <div>
      <PageHeader title="Daily business report" description="Mock report data until live integrations are configured." />
      <div className="grid gap-4 sm:grid-cols-2">
        {values.map(([title, value]) => (
          <article key={title} className="rounded-xl border border-slate-200 bg-white p-5">
            <p className="text-sm text-slate-500">{title}</p>
            <p className="mt-2 text-2xl font-bold">{value}</p>
          </article>
        ))}
      </div>
    </div>
  )
}
