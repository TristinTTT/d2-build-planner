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

  const [selectedClassId, setSelectedClassId] = useState<number | null>(null)
  
  return (
    <main>
      <h1>Diablo II Build Planner</h1>
      <p>Create and save Diablo II character builds.</p>

      <h2>Classes</h2>

        <div>
          {classes.map(characterClass => (
            <button
              key={characterClass.id}
              onClick={() => setSelectedClassId(characterClass.id)}
            >
              {characterClass.name}
            </button>
          ))}
        </div>
      <p>Selected class ID: {selectedClassId}</p>
    </main>
  )
}

export default App