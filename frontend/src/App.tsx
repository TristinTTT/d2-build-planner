import { useEffect, useState } from 'react'
import ClassSelector from './components/ClassSelector'
import type {Build, CharacterClass, Skill,} from './types'


function App() {
  const [classes, setClasses] = useState<CharacterClass[]>([])

  useEffect(() => {
    fetch('http://localhost:8000/classes')
      .then(response => response.json())
      .then(data => setClasses(data))
  }, [])

  const [errorMessage, setErrorMessage] = useState<string | null>(null)

  const [selectedClassId, setSelectedClassId] = useState<number | null>(null)

  const [skills, setSkills] = useState<Skill[]>([])

  const [skillPoints, setSkillPoints] = useState<Record<number, number>>({})

  const [buildName, setBuildName] = useState('')

  const [savedBuild, setSavedBuild] = useState<Build | null>(null)

  function selectClass(classId: number) {
    setSelectedClassId(classId)
    setSkillPoints({})
  }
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
  function createBuild() {
    setErrorMessage(null)

    if (selectedClassId === null) {
      setErrorMessage('Please enter a class.')
      return
    }

    if (buildName.trim() === '') {
      setErrorMessage('Please enter a build name.')
      return
    }

    const allocations = Object.entries(skillPoints)
      .filter(([, points]) => points > 0)
      .map(([skillId, points]) => ({
        skill_id: Number(skillId),
        points: points,
      }))

    const buildData = {
      name: buildName,
      class_id: selectedClassId,
      skills: allocations,
    }

    fetch('http://localhost:8000/builds', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(buildData),
    })
    .then(response => {
      if (!response.ok) {
        return response.json().then(errorData => {
          throw new Error(errorData.detail)
        })
      }

      return response.json()
    })
    .then(data => {
      setSavedBuild(data)
      setErrorMessage(null)
    })
    .catch(error => setErrorMessage(error.message))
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

        <ClassSelector
          classes={classes}
          onClassSelect={selectClass}
        />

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
        <button onClick={createBuild}>
          Save Build
        </button>
        {savedBuild !== null && (
          <div>
            <h2>Saved Build</h2>
            <p>Build ID: {savedBuild.id}</p>
            <p>Name: {savedBuild.name}</p>
            <p>Class ID: {savedBuild.class_id}</p>
          </div>
        )}
        {errorMessage !== null && (
        <p>{errorMessage}</p>
        )}
      <p>Selected class ID: {selectedClassId}</p>
    </main>
  )
}

export default App