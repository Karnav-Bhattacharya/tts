import { useState } from "react"

export default function App() {

  const [input,setInput] = useState("")
  const [output,setOutput] = useState("")

  const run = () => {

    setOutput("")   // clear previous output

    const ws = new WebSocket("ws://localhost:8001/ws")

    ws.onopen = () => {
      console.log("WS opened")
      ws.send(input)
    }

    ws.onmessage = (event) => {
      console.log("token:", event.data)
      setOutput(prev => prev + event.data)
    }

    ws.onclose = () => {
      console.log("WS closed")
    }
  }

  return (
    <div style={{padding:40}}>
      <h2>TTS LLM</h2>

      <textarea
        rows={5}
        style={{width:500}}
        value={input}
        onChange={e=>setInput(e.target.value)}
      />

      <br/><br/>

      <button onClick={run}>Generate</button>

      <h3>Output</h3>
      <div style={{whiteSpace:"pre-wrap"}}>
        {output}
      </div>
    </div>
  )
}