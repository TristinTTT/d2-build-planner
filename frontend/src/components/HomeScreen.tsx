type HomeScreenProps = {
  onCreateBuild: () => void
}

function HomeScreen({
  onCreateBuild,
}: HomeScreenProps) {
  return (
    <section>
      <h2>Diablo II Build Planner</h2>

      <button onClick={onCreateBuild}>
        Create Build
      </button>

      <button disabled>
        Load Build
      </button>
    </section>
  )
}

export default HomeScreen