import { useEffect, useState } from 'react'

type CharacterClass = {
  id: number
  name: string
}

type Skill = {
  id: number
  class_id: number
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

  const [skills, setSkills] = useState<Skill[]>([])

  const [skillPoints, setSkillPoints] = useState<Record<number, number>>({})

  const [buildName, setBuildName] = useState('')

  function changeSkillPoints(skillId: number, amount: number) {
    setSkillPoints(currentPoints => {
      const oldPoints = currentPoints[skillId] ?? 0

      const newPoints = Math.min(
        20,
        Math.max(0, oldPoints + amount)
      )

      return {
        ...currentPoints,
        [skillId]: newPoints,
      }
    })
  }  

  useEffect(() => {
    if (selectedClassId === null) {
      return
    }

    fetch(`http://localhost:8000/classes/${selectedClassId}/skills`)
      .then(response => response.json())
      .then(data => setSkills(data))
  }, [selectedClassId])
  
  return (
    <main>
      <h1>Diablo II Build Planner</h1>
      <p>Create and save Diablo II character builds.</p>

      <h2>Classes</h2>

        <div>
          {classes.map(characterClass => (
            <button
              key={characterClass.id}
              onClick={() =>{ setSelectedClassId(characterClass.id)
              setSkillPoints({})
              }
            }
            >
              {characterClass.name}
            </button>
          ))}
        </div>

        <div>
          <label htmlFor="build-name">Build Name:</label>

          <input
            id="build-name"
            type="text"
            value={buildName}
            onChange={event => setBuildName(event.target.value)}
          />
          <p>Build name: {buildName}</p>
        </div>

        <div>
          {skills.map(skill => (
            <div key={skill.id}>
              <span>{skill.name}</span>

              <button onClick={() => changeSkillPoints(skill.id, -1)}>
                -
              </button>

              <span>{skillPoints[skill.id] ?? 0}</span>

              <button onClick={() => changeSkillPoints(skill.id, 1)}>
                +
              </button>
            </div>
          ))}
        </div>
      <p>Selected class ID: {selectedClassId}</p>
    </main>
  )
}

export default App