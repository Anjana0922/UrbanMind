import { useApi } from '../api/useApi'

export default function BackendStatus() {
  const { loading, data, reload } = useApi('/api/health')
  const online = data?.database === 'connected'
  const label = loading ? 'Checking backend' : online ? 'Backend connected' : 'Backend offline'
  const tone = loading ? '' : online ? 'online' : 'offline'

  return (
    <button type="button" className={`status ${tone}`} onClick={reload} title="Check again">
      {label}
    </button>
  )
}
