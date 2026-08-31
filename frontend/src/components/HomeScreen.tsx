import { useState } from "react"

type HomeScreenProps = {
  onCreateBuild: () => void
  onLoadBuild: (buildID: number) => void
}

function HomeScreen({
  onCreateBuild,
  onLoadBuild
}: HomeScreenProps) {
    const [loadBuildId, setLoadBuildId] = useState('')
  return (
    <section>
      <h2>Diablo II Build Planner</h2>

      <button onClick={onCreateBuild}>
        Create Build
      </button>
        <div>
            <input
            type="number"
            placeholder="Build ID"
            value={loadBuildId}
            onChange={event => setLoadBuildId(event.target.value)}
            />

            <button
            onClick={() => onLoadBuild(Number(loadBuildId))}
            >
            Load Build
            </button>
        </div>
    </section>
  )
}
export default HomeScreen