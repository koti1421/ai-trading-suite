const items = ['Dashboard', 'History', 'Watchlist', 'Market']

export default function Sidebar({ active, onChange }) {
  return (
    <aside className="w-full md:w-60 bg-card/80 rounded-2xl p-4 border border-white/10">
      <h1 className="text-xl font-bold text-white mb-6">AI Trading Suite</h1>
      <nav className="space-y-2">
        {items.map((item) => (
          <button
            key={item}
            onClick={() => onChange(item)}
            className={`w-full text-left px-3 py-2 rounded-xl transition ${
              active === item ? 'bg-accent text-ink font-semibold' : 'text-slate-200 hover:bg-white/10'
            }`}
          >
            {item}
          </button>
        ))}
      </nav>
    </aside>
  )
}
