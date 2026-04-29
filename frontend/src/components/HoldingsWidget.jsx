export default function HoldingsWidget({ portfolio }) {
  if (!portfolio) return null

  return (
    <section className="bg-card/80 rounded-2xl p-4 border border-white/10">
      <h2 className="text-lg text-white font-semibold mb-3">Current Holdings</h2>
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 mb-4">
        <Metric label="Total Balance" value={`$${portfolio.total_balance.toLocaleString()}`} />
        <Metric label="Cash" value={`$${portfolio.cash.toLocaleString()}`} />
        <Metric label="Positions" value={portfolio.active_positions.length} />
      </div>
      <div className="space-y-2">
        {portfolio.active_positions.map((p) => (
          <div key={`${p.symbol}-${p.asset_type}`} className="bg-black/20 rounded-xl px-3 py-2 flex justify-between">
            <div>
              <div className="text-white font-medium">{p.symbol}</div>
              <div className="text-xs text-slate-300">{p.asset_type} · Qty {p.quantity}</div>
            </div>
            <div className={`font-semibold ${p.pnl >= 0 ? 'text-accent' : 'text-bad'}`}>
              {p.pnl >= 0 ? '+' : ''}${p.pnl.toFixed(2)}
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}

function Metric({ label, value }) {
  return (
    <div className="bg-black/20 rounded-xl p-3">
      <div className="text-xs text-slate-400">{label}</div>
      <div className="text-white font-semibold">{value}</div>
    </div>
  )
}
