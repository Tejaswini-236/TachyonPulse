

import { useEffect, useRef } from 'react'
import * as d3 from 'd3'

const fallbackData = {
  name: 'TachyonPulse',
  children: [
    {
      name: 'Backend',
      children: [
        { name: 'async_stack', value: 35 },
        { name: 'thread_dump', value: 25 },
      ],
    },
    {
      name: 'Simulator',
      children: [
        { name: 'cpu_workload', value: 30 },
        { name: 'memory_workload', value: 20 },
      ],
    },
  ],
}

function buildFoldedStackData(foldedData) {
  const root = { name: 'TachyonPulse', children: [] }

  if (!foldedData?.folded_stacks?.length) {
    return null
  }

  foldedData.folded_stacks.forEach((stack) => {
    const parts = stack.split(';').filter(Boolean)

    if (parts.length < 2) return

    const lastPart = parts[parts.length - 1]
    const match = lastPart.match(/^(.*?)\s+(\d+)$/)

    const count = match ? Number(match[2]) : 1

    if (match) {
      parts[parts.length - 1] = match[1]
    }

    let current = root

    parts.forEach((part, index) => {
      if (index === 0 && part === 'TachyonPulse') return

      current.children = current.children || []

      let child = current.children.find(
        item => item.name === part
      )

      if (!child) {
        child = { name: part, children: [] }
        current.children.push(child)
      }

      if (index === parts.length - 1) {
        child.value = (child.value || 0) + count
      }

      current = child
    })
  })

  return root
}

function buildFrameChain(frames) {
  if (!Array.isArray(frames) || frames.length === 0) {
    return { name: 'No stack frames', value: 1 }
  }

  return frames.reduceRight((child, frame, index) => ({
    name: frame.function || `Frame ${index + 1}`,
    line: frame.line,
    children: child ? [child] : undefined,
    value: child ? undefined : 1,
  }), null)
}

function buildStackData(asyncData, threadData) {
  const children = []

  if (asyncData?.tasks?.length) {
    children.push({
      name: 'Async Tasks',
      children: asyncData.tasks.map((task, index) => ({
        name: task.task_name || `Task ${index + 1}`,
        children: [buildFrameChain(task.stack)],
      })),
    })
  }

  if (threadData?.threads?.length) {
    children.push({
      name: 'OS Threads',
      children: threadData.threads.map((thread, index) => ({
        name: thread.thread_name || `Thread ${index + 1}`,
        children: [buildFrameChain(thread.stack_trace)],
      })),
    })
  }

  return children.length
    ? { name: 'TachyonPulse', children }
    : fallbackData
}

function Flamegraph({ asyncData, threadData, foldedData }) {
  const svgRef = useRef(null)

  useEffect(() => {
    const width = 1000
    const height = 360

    const stackData =
      buildFoldedStackData(foldedData) ||
      buildStackData(asyncData, threadData)

    const svg = d3.select(svgRef.current)
    svg.selectAll('*').remove()

    const root = d3.hierarchy(stackData)
      .sum(d => d.value || 0)
      .sort((a, b) => b.value - a.value)

    d3.partition().size([width, height])(root)

    const color = d3.scaleOrdinal(d3.schemeTableau10)

    const nodes = root.descendants().filter(d => d.depth > 0)

    const groups = svg
      .attr('viewBox', `0 0 ${width} ${height}`)
      .attr('preserveAspectRatio', 'xMidYMid meet')
      .selectAll('g')
      .data(nodes)
      .join('g')
      .attr('transform', d =>
        `translate(${d.x0}, ${height - d.y1})`
      )

    groups.append('rect')
      .attr('width', d => Math.max(0, d.x1 - d.x0 - 2))
      .attr('height', d => Math.max(0, d.y1 - d.y0 - 2))
      .attr('fill', d =>
        color(d.depth === 1 ? d.data.name : d.parent.data.name)
      )
      .attr('rx', 4)
      .attr('stroke', '#101827')
      .attr('stroke-width', 1)

    groups.append('text')
      .attr('x', 6)
      .attr('y', 22)
      .attr('fill', 'white')
      .style('font-size', '13px')
      .style('pointer-events', 'none')
      .text(d => d.x1 - d.x0 > 65 ? d.data.name : '')

    groups.append('title')
      .text(d =>
        `${d.data.name}: ${d.value} samples`
      )

  }, [asyncData, threadData, foldedData])

  return (
    <div className="flamegraph-container">
      <h2>Live Folded Stack Flamegraph</h2>
      <p>
        Async Tasks, OS Threads and Collapsed Stack Samples
      </p>
      <svg ref={svgRef} width="100%" />
    </div>
  )
}

export default Flamegraph
