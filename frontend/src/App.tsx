import { useEffect, useState } from 'react'

type CharacterClass = {
  id: number
  name: string
}

function App() {
  const [classes, setClasses] = useState<CharacterClass[]>([])

  useEffect(() => {
    fetch('http://localhost:8000/classes')
      .then(response => response.json())
      .then(data => setClasses(data))
  }, [])

  return (
    <main>
      <h1>Diablo II Build Planner</h1>
      <p>Create and save Diablo II character builds.</p>

      <h2>Classes</h2>

      <ul>
        {classes.map(characterClass => (
          <li key={characterClass.id}>
            {characterClass.name}
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App