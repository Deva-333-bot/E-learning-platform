import { useState } from 'react'

function App() {
  const [role, setRole] = useState("student")

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold text-blue-600">E-Learning Platform</h1>
      <p>Welcome! You are logged in as: <strong>{role}</strong></p>
    </div>
  )
}

export default App
