import { useState } from 'react'
import {
  BarChart3,
  Bot,
  CalendarDays,
  CheckSquare,
  Clock3,
  Inbox,
  LayoutDashboard,
  Menu,
  Settings as SettingsIcon,
  Users,
} from 'lucide-react'
import Dashboard from './pages/Dashboard'
import Assistant from './pages/Assistant'
import Emails from './pages/Emails'
import CalendarPage from './pages/CalendarPage'
import Leads from './pages/Leads'
import Approvals from './pages/Approvals'
import Reports from './pages/Reports'
import History from './pages/History'
import Settings from './pages/Settings'

const navigation = [
  { label: 'Dashboard', icon: LayoutDashboard, page: 'Dashboard' },
  { label: 'AI Assistant', icon: Bot, page: 'AI Assistant' },
  { label: 'Emails', icon: Inbox, page: 'Emails' },
  { label: 'Calendar', icon: CalendarDays, page: 'Calendar' },
  { label: 'Leads', icon: Users, page: 'Leads' },
  { label: 'Approvals', icon: CheckSquare, page: 'Approvals' },
  { label: 'Reports', icon: BarChart3, page: 'Reports' },
  { label: 'Execution history', icon: Clock3, page: 'History' },
  { label: 'Settings', icon: SettingsIcon, page: 'Settings' },
]

function App() {
  const [activePage, setActivePage] = useState('Dashboard')
  const [menuOpen, setMenuOpen] = useState(false)

  const pages = {
    Dashboard: <Dashboard />,
    'AI Assistant': <Assistant />,
    Emails: <Emails />,
    Calendar: <CalendarPage />,
    Leads: <Leads />,
    Approvals: <Approvals />,
    Reports: <Reports />,
    History: <History />,
    Settings: <Settings />,
  }

  return (
    <div className="min-h-screen bg-slate-100 text-slate-900">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-200 bg-brand-950 text-white md:block">
        <div className="flex h-20 items-center gap-3 px-6">
          <div className="grid h-10 w-10 place-items-center rounded-xl bg-brand-500">
            <Bot size={22} />
          </div>
          <div>
            <p className="text-sm font-semibold">Operations Agent</p>
            <p className="text-xs text-slate-400">Business workspace</p>
          </div>
        </div>
        <nav className="space-y-1 px-3 py-4">
          {navigation.map(({ label, icon: Icon, page }) => (
            <button
              key={label}
              type="button"
              className={`flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm ${
                activePage === page ? 'bg-brand-600 text-white' : 'text-slate-300 hover:bg-slate-800'
              }`}
              onClick={() => {
                setActivePage(page)
                setMenuOpen(false)
              }}
            >
              <Icon size={18} />
              {label}
            </button>
          ))}
        </nav>
      </aside>

      <main className="md:ml-64">
        <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-white px-6 lg:px-8">
          <div>
            <button type="button" onClick={() => setMenuOpen(!menuOpen)} className="mb-1 md:hidden" aria-label="Open navigation">
              <Menu size={22} />
            </button>
            <p className="text-xs font-medium uppercase tracking-wider text-slate-500">Workspace</p>
            <h1 className="text-xl font-semibold">{activePage}</h1>
          </div>
          <span className="rounded-full bg-amber-50 px-3 py-1 text-xs font-semibold text-amber-700">Mock mode</span>
        </header>

        <div className="mx-auto max-w-7xl px-6 py-8 lg:px-8">
          {menuOpen && (
            <nav className="mb-4 rounded-xl border border-slate-200 bg-white p-2 md:hidden">
              {navigation.map(({ label, page }) => (
                <button key={label} type="button" onClick={() => { setActivePage(page); setMenuOpen(false) }} className="block w-full rounded-lg px-3 py-2 text-left text-sm hover:bg-slate-100">
                  {label}
                </button>
              ))}
            </nav>
          )}
          {pages[activePage]}
        </div>
      </main>
    </div>
  )
}

export default App

