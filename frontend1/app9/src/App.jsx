import { useState } from 'react'




function App() {
  const [count, setCount] = useState(0)

  return (
    <div className="App">
      <header className="App-header">
        <img src={heroImg} className="App-logo" alt="hero" />
        <p>Count: {count}</p>
        <button onClick={() => setCount((c) => c + 1)}>Increment</button>
      </header>
    </div>
  )
}

export default App