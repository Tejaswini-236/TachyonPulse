
import Flamegraph from './Flamegraph'
import './App.css'

function App() {
  return (
    <main className="dashboard">
      <header className="dashboard-header">
        <div>
          <h1>TachyonPulse</h1>
          <p>Async-Aware Stack Reconstruction Dashboard</p>
        </div>
        <span className="status">● System Ready</span>
      </header>

      <section className="stats">
        <div className="stat-card">
          <h3>Stack Analysis</h3>
          <p>Active</p>
        </div>
        <div className="stat-card">
          <h3>CPU Workload</h3>
          <p>Monitored</p>
        </div>
        <div className="stat-card">
          <h3>Thread Dumps</h3>
          <p>Available</p>
        </div>
      </section>

      <section className="chart-card">
        <Flamegraph />
      </section>

      <footer>
        TachyonPulse | Week 2 - Stack Visualization
      </footer>
    </main>
  )
}

export default App
