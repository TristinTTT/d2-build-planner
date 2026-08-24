import type { CharacterClass } from '../types'

type ClassSelectorProps = {
  classes: CharacterClass[]
  onClassSelect: (classId: number) => void
}

function ClassSelector({
  classes,
  onClassSelect,
}: ClassSelectorProps) {
  return (
    <div>
      {classes.map(characterClass => (
        <button
          key={characterClass.id}
          onClick={() => onClassSelect(characterClass.id)}
        >
          {characterClass.name}
        </button>
      ))}
    </div>
  )
}

export default ClassSelector