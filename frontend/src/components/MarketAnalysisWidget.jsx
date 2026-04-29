import { useState } from 'react'

export default function MarketAnalysisWidget({ onAnalyze, analysis, loading }) {
  const [ticker, setTicker] = useState('AAPL')

  const health = analysis ? Math.round(((analysis.score + 1) / 2) * 100) : 50

  return (
    <section className="bg-card/80 rounded-2xl p-4 border border-white/10">
      <h2 className="text-lg text-white font-semibold mb-3">Market Analysis</h2>
      <div className="flex gap-2 mb-4">
        <input
          value={ticker}
          onChange={(e) => setTicker(e.target.value.toUpperCase())}
          className="bg-black/30 border border-white/20 rounded-lg px-3 py-2 text-white w-40"
          placeholder="Ticker"
        />
        <button
          onClick={() => onAnalyze(ticker)}
          className="bg-accent text-ink px-4 py-2 rounded-lg font-semibold"
          disabled={loading}
        >
          {loading ? 'Checking...' : 'Analyze'}
        </button>
      </div>

      <div className="mb-2 text-slate-300 text-sm">Health Score</div>
      <div className="h-4 bg-black/30 rounded-full overflow-hidden mb-4">
        <div className="h-full bg-accent" style={{ width: `${health}%` }} />
      </div>

      {analysis && (
        <div className="space-y-1 text-sm">
          <div className="text-white">Ticker: <b>{analysis.ticker}</b></div>
          <div className="text-white">Bot Status: <b>{analysis.action}</b></div>
          <div className="text-slate-300">Score: {analysis.score}</div>
          <div className="text-slate-300">Confidence: {(analysis.confidence * 100).toFixed(0)}%</div>
        </div>
      )}
    </section>
  )
}
