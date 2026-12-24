import { useEffect, useState } from 'react'
import { getJson } from './client'

// source is an API path, or a loader function declared outside a component
export function useApi(source) {
  const [attempt, setAttempt] = useState(0)
  const [state, setState] = useState({ loading: true, data: null, error: '' })

  useEffect(() => {
    const controller = new AbortController()
    const request = typeof source === 'function'
      ? source(controller.signal)
      : getJson(source, controller.signal)

    request
      .then((data) => setState({ loading: false, data, error: '' }))
      .catch((error) => {
        if (error.name !== 'AbortError') {
          setState({ loading: false, data: null, error: error.message })
        }
      })
    return () => controller.abort()
  }, [source, attempt])

  function reload() {
    setState({ loading: true, data: null, error: '' })
    setAttempt((value) => value + 1)
  }

  return { ...state, reload }
}
