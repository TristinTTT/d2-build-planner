import { useEffect, useState } from 'react'
import ClassSelector from './components/ClassSelector'
import BuildEditor from './components/BuildEditor'
import HomeScreen from './components/HomeScreen'
import type {Build, CharacterClass, Skill,} from './types'

type AppScreen = 'home' | 'class-select' | 'editor'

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

  const [screen, setScreen] = useState<AppScreen>('home')

  const [buildId, setBuildId] = useState<number | null>(null)

  const [saveMessage, setSaveMessage] = useState<string | null>(null)

  const selectedClass = classes.find(
    characterClass => characterClass.id === selectedClassId
  )

  function createNewBuild() {
    setSelectedClassId(null)
    setBuildName('')
    setSkillPoints({})
    setSkills([])
    setErrorMessage(null)
    setBuildId(null)

    setScreen('class-select')
  }

  function selectClass(classId: number) {
    setSelectedClassId(classId)
    setSkillPoints({})
    setScreen('editor')
  }

  function changeClass() {
    setSelectedClassId(null)
    setSkillPoints({})
    setSkills([])
    setErrorMessage(null)
    setScreen('class-select')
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

  function saveBuild() {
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

    const url =
      buildId === null
        ? 'http://localhost:8000/builds'
        : `http://localhost:8000/builds/${buildId}`

    const method =
      buildId === null
        ? 'POST'
        : 'PUT'

    fetch(url, {
      method: method,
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
      setBuildId(data.id)
      setSaveMessage('Build saved')
      setErrorMessage(null)
    })
    .catch(error => setErrorMessage(error.message))
  }
  
  function loadBuild(buildIdToLoad: number) {
    setErrorMessage(null)

    fetch(`http://localhost:8000/builds/${buildIdToLoad}`)
      .then(response => {
        if (!response.ok) {
          return response.json().then(errorData => {
            throw new Error(errorData.detail)
          })
        }

        return response.json()
      })
      .then((build: Build) => {
        const loadedSkillPoints: Record<number, number> = {}

        for (const allocation of build.skills) {
          loadedSkillPoints[allocation.skill_id] = allocation.points
        }

        setBuildId(build.id)
        setBuildName(build.name)
        setSelectedClassId(build.class_id)
        setSkillPoints(loadedSkillPoints)
        setScreen('editor')
      })
      .catch(error => {
        setErrorMessage(error.message)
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
      {screen === 'home' && (
        <HomeScreen
          onCreateBuild={createNewBuild}
          onLoadBuild={loadBuild}
        />
      )}

      {screen === 'class-select' && (
        <ClassSelector
          classes={classes}
          onClassSelect={selectClass}
        />
      )}

      {screen === 'editor' && selectedClass !== undefined && (
        <BuildEditor
          className={selectedClass.name}
          buildName={buildName}
          skills={skills}
          skillPoints={skillPoints}
          errorMessage={errorMessage}
          onBuildNameChange={setBuildName}
          onPointChange={changeSkillPoints}
          onSave={saveBuild}
          onChangeClass={changeClass}
        />
      )}
    </main>
  )
}

export default App