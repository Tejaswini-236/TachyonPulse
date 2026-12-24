

import { useEffect, useState } from 'react'
import Flamegraph from './Flamegraph'
import './App.css'

const API = 'http://127.0.0.1:8000'

function App() {
  const [metrics, setMetrics] = useState(null)
  const [asyncData, setAsyncData] = useState(null)
  const [threadData, setThreadData] = useState(null)
  const [foldedData, setFoldedData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    const fetchData = async () => {
      try {
        const [
          metricsRes,
          asyncRes,
          threadRes,
          foldedRes,
        ] = await Promise.all([
          fetch(`${API}/system-metrics`),
          fetch(`${API}/async-stacks`),
          fetch(`${API}/thread-dumps`),
          fetch(`${API}/folded-stacks`),
        ])

        if (
          !metricsRes.ok ||
          !asyncRes.ok ||
          !threadRes.ok ||
          !foldedRes.ok
        ) {
          throw new Error('One or more API requests failed')
        }

        const [
          metricsJson,
          asyncJson,
          threadJson,
          foldedJson,
        ] = await Promise.all([
          metricsRes.json(),
          asyncRes.json(),
          threadRes.json(),
          foldedRes.json(),
        ])

        if (active) {
          setMetrics(metricsJson.system_metrics)
          setAsyncData(asyncJson)
          setThreadData(threadJson)
          setFoldedData(foldedJson)
          setError('')
        }
      } catch (err) {
        if (active) {
          setError(err.message)
        }
      }
    }

    fetchData()
    const interval = setInterval(fetchData, 5000)

    return () => {
      active = false
      clearInterval(interval)
    }
  }, [])

  return (
    <main className="dashboard">
      <header className="dashboard-header">
        <div>
          <h1>TachyonPulse</h1>
          <p>Async-Aware Stack Reconstruction Dashboard</p>
        </div>

        <span className="status">
          ● System {error ? 'Connection Error' : 'Monitoring'}
        </span>
      </header>

      {error && (
        <p className="error-message">
          API Error: {error}
        </p>
      )}

      <section className="stats">
        <div className="stat-card">
          <h3>CPU Usage</h3>
          <p>
            {metrics
              ? `${metrics.cpu_usage_percent}%`
              : 'Loading...'}
          </p>
        </div>

        <div className="stat-card">
          <h3>Memory Usage</h3>
          <p>
            {metrics
              ? `${metrics.memory_usage_percent}%`
              : 'Loading...'}
          </p>
          {metrics && (
            <small>
              {metrics.used_memory_gb} GB /
              {' '}{metrics.total_memory_gb} GB
            </small>
          )}
        </div>

        <div className="stat-card">
          <h3>Async Tasks</h3>
          <p>
            {asyncData
              ? asyncData.total_tasks
              : 'Loading...'}
          </p>
        </div>

        <div className="stat-card">
          <h3>Folded Stack Samples</h3>
          <p>
            {foldedData
              ? foldedData.total_samples
              : 'Loading...'}
          </p>
        </div>
      </section>

      <section className="chart-card">
        <Flamegraph
          asyncData={asyncData}
          threadData={threadData}
          foldedData={foldedData}
        />
      </section>

      <section className="chart-card">
        <h2>Async Stack Information</h2>

        {asyncData ? (
          asyncData.tasks.map((task, index) => (
            <div key={`${task.task_name}-${index}`}>
              <h3>{task.task_name}</h3>
              <p>Status: {task.status}</p>

              <ul>
                {task.stack.map((frame, frameIndex) => (
                  <li key={frameIndex}>
                    {frame.function} — Line {frame.line}
                  </li>
                ))}
              </ul>
            </div>
          ))
        ) : (
          <p>Loading async tasks...</p>
        )}
      </section>

      <section className="chart-card">
        <h2>OS Thread Dumps</h2>

        <h3>
          Total Threads: {threadData
            ? threadData.total_threads
            : 'Loading...'}
        </h3>

        {threadData ? (
          threadData.threads.map((thread, index) => (
            <div key={`${thread.thread_name}-${index}`}>
              <h3>{thread.thread_name}</h3>
              <p>Thread ID: {thread.thread_id}</p>
              <p>
                Status: {thread.is_alive ? 'Alive' : 'Stopped'}
              </p>

              <ul>
                {thread.stack_trace.map((frame, frameIndex) => (
                  <li key={frameIndex}>
                    {frame.function} — Line {frame.line}
                  </li>
                ))}
              </ul>
            </div>
          ))
        ) : (
          <p>Loading thread dumps...</p>
        )}
      </section>

      <footer>
        TachyonPulse | Folded Stack Integration
      </footer>
    </main>
  )
}

export default App
