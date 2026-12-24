import { useEffect, useState } from 'react'
import { getJson } from './client'

export function useApi(path) {
  const [attempt, setAttempt] = useState(0)
  const [state, setState] = useState({ loading: true, data: null, error: '' })

  useEffect(() => {
    const controller = new AbortController()
    getJson(path, controller.signal)
      .then((data) => setState({ loading: false, data, error: '' }))
      .catch((error) => {
        if (error.name !== 'AbortError') {
          setState({ loading: false, data: null, error: error.message })
        }
      })
    return () => controller.abort()
  }, [path, attempt])

  function reload() {
    setState({ loading: true, data: null, error: '' })
    setAttempt((value) => value + 1)
  }

  return { ...state, reload }
}
