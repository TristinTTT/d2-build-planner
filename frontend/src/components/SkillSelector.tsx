import type { Skill } from '../types'

type SkillSelectorProps = {
  skills: Skill[]
  skillPoints: Record<number, number>
  onPointChange: (skillId: number, amount: number) => void
}

function SkillSelector({
  skills,
  skillPoints,
  onPointChange,
}: SkillSelectorProps) {
  return (
    <div>
      <h2>Skills</h2>

      {skills.map(skill => (
        <div key={skill.id}>
          <span>{skill.name}</span>

          <button onClick={() => onPointChange(skill.id, -1)}>
            -
          </button>

          <span>{skillPoints[skill.id] ?? 0}</span>

          <button onClick={() => onPointChange(skill.id, 1)}>
            +
          </button>
        </div>
      ))}
    </div>
  )
}

export default SkillSelector