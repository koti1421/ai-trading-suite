import { useEffect, useState } from 'react'
import Sidebar from './components/Sidebar'
import HoldingsWidget from './components/HoldingsWidget'
import MarketAnalysisWidget from './components/MarketAnalysisWidget'
import { getAnalysis, getHistory, getPortfolio, getWatchlist } from './data/api'

export default function App() {
  const [active, setActive] = useState('Dashboard')
  const [portfolio, setPortfolio] = useState(null)
  const [history, setHistory] = useState([])
  const [watchlist, setWatchlist] = useState([])
  const [analysis, setAnalysis] = useState(null)
  const [loadingAnalysis, setLoadingAnalysis] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    async function load() {
      try {
        const [p, h, w] = await Promise.all([getPortfolio(), getHistory(), getWatchlist()])
        setPortfolio(p)
        setHistory(h)
        setWatchlist(w)
      } catch (e) {
        setError(e.message || 'Failed to load data')
      }
    }
    load()
  }, [])

  async function onAnalyze(ticker) {
    if (!ticker) return
    setLoadingAnalysis(true)
    setError('')
    try {
      const data = await getAnalysis(ticker)
      setAnalysis(data)
      setActive('Market')
    } catch (e) {
      setError(e.message || 'Analysis failed')
    } finally {
      setLoadingAnalysis(false)
    }
  }

  return (
    <div className="min-h-screen bg-ink text-white p-4 md:p-6">
      <div className="max-w-7xl mx-auto flex flex-col md:flex-row gap-4">
        <Sidebar active={active} onChange={setActive} />

        <main className="flex-1 space-y-4">
          <header className="bg-card/80 rounded-2xl p-4 border border-white/10">
            <h2 className="text-xl font-bold">Mercury Quant Workspace</h2>
            <p className="text-slate-300 text-sm">
              Non-trader friendly dashboard for holdings, watchlist, and market health.
            </p>
            {error ? <div className="mt-2 text-sm text-bad">{error}</div> : null}
          </header>

          {(active === 'Dashboard' || active === 'Market') && (
            <div className="grid grid-cols-1 xl:grid-cols-2 gap-4">
              <HoldingsWidget portfolio={portfolio} />
              <MarketAnalysisWidget onAnalyze={onAnalyze} analysis={analysis} loading={loadingAnalysis} />
            </div>
          )}

          {active === 'History' && (
            <section className="bg-card/80 rounded-2xl p-4 border border-white/10">
              <h2 className="text-lg font-semibold mb-3">Trade History</h2>
              <div className="space-y-2">
                {history.map((t) => (
                  <div key={t.id} className="bg-black/20 rounded-xl p-3 flex justify-between gap-2">
                    <div>
                      <div className="font-semibold">{t.symbol}</div>
                      <div className="text-xs text-slate-400">{t.asset_type} · {t.reason}</div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm">{t.side} x{t.quantity}</div>
                      <div className="text-xs text-slate-400">${t.price}</div>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          {active === 'Watchlist' && (
            <section className="bg-card/80 rounded-2xl p-4 border border-white/10">
              <h2 className="text-lg font-semibold mb-3">Watchlist</h2>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {watchlist.map((w) => (
                  <div key={w.symbol} className="bg-black/20 rounded-xl p-3 flex justify-between">
                    <div>
                      <div className="font-semibold">{w.symbol}</div>
                      <div className="text-xs text-slate-400">{w.company}</div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm">{w.action}</div>
                      <div className="text-xs text-slate-400">Score {w.score}</div>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}
        </main>
      </div>
    </div>
  )
}
