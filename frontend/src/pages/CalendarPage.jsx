import PageHeader from '../components/PageHeader'
import EmptyState from '../components/EmptyState'

export default function CalendarPage() {
  return (
    <div>
      <PageHeader title="Calendar and meetings" description="Calendar events are prepared only after approval." />
      <EmptyState title="No real calendar connected" detail="Mock availability and event preparation are available from the API and assistant." />
    </div>
  )
}
