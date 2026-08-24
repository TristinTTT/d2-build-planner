export type CharacterClass = {
  id: number
  name: string
}

export type Skill = {
  id: number
  class_id: number
  name: string
}

export type SkillAllocation = {
  skill_id: number
  points: number
}

export type Build = {
  id: number
  name: string
  class_id: number
  skills: SkillAllocation[]
}