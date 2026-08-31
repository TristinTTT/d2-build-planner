import type { Skill } from '../types'
import SkillSelector from './SkillSelector'

type BuildEditorProps = {
  className: string
  buildName: string
  skills: Skill[]
  skillPoints: Record<number, number>
  errorMessage: string | null
  onBuildNameChange: (name: string) => void
  onPointChange: (skillId: number, amount: number) => void
  onSave: () => void
  onChangeClass: () => void
}

function BuildEditor({
  className,
  buildName,
  skills,
  skillPoints,
  errorMessage,
  onBuildNameChange,
  onPointChange,
  onSave,
  onChangeClass,
}: BuildEditorProps) {
  return (
    <section>
      <div>
        <h2>{className} Build</h2>

        <button onClick={onChangeClass}>
          Change Class
        </button>
      </div>

      <div>
        <label htmlFor="build-name">
          Build Name:
        </label>

        <input
          id="build-name"
          type="text"
          value={buildName}
          onChange={event => onBuildNameChange(event.target.value)}
        />
      </div>

      <div>
        <div>
          <h2>Inventory</h2>
          <p>Inventory coming soon.</p>
        </div>

        <SkillSelector
          skills={skills}
          skillPoints={skillPoints}
          onPointChange={onPointChange}
        />
      </div>

      <button onClick={onSave}>
        Save Build
      </button>

      {errorMessage !== null && (
        <p>{errorMessage}</p>
      )}
    </section>
  )
}

export default BuildEditor