import { useApi } from '../api/useApi'

// Shows a warning only when the backend cannot be reached
export default function BackendStatus() {
  const { loading, data, reload } = useApi('/api/health')

  if (loading || data?.database === 'connected') return null

  return (
    <button type="button" className="status" onClick={reload}>
      Backend is not reachable. Start it, then click here to check again.
    </button>
  )
}