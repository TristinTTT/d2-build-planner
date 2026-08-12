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

      <select
        value={selectedClassId ?? ''}
        onChange={event => setSelectedClassId(Number(event.target.value))}
      >
        
        <option value="">Select a class</option>

        {classes.map(characterClass => (
          <option
            key={characterClass.id}
            value={characterClass.id}
          >
            {characterClass.name}
          </option>
        ))}
      </select>
      <p>Selected class ID: {selectedClassId}</p>
    </main>
  )
}

export default App