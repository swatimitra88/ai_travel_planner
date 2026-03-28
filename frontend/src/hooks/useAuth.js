/**
 * useAuth — manages Atlas user authentication.
 */
import { useState, useEffect, useCallback } from 'react'

const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'
const TOKEN_KEY = 'atlas_auth_token'
const USER_KEY  = 'atlas_auth_user'

function getStoredToken() {
  return localStorage.getItem(TOKEN_KEY) || sessionStorage.getItem(TOKEN_KEY) || null
}

function getStoredUser() {
  try {
    const raw = localStorage.getItem(USER_KEY) || sessionStorage.getItem(USER_KEY)
    return raw ? JSON.parse(raw) : null
  } catch { return null }
}

function storeAuth(token, user, rememberMe) {
  const storage = rememberMe ? localStorage : sessionStorage
  const other   = rememberMe ? sessionStorage : localStorage
  storage.setItem(TOKEN_KEY, token)
  storage.setItem(USER_KEY, JSON.stringify(user))
  other.removeItem(TOKEN_KEY)
  other.removeItem(USER_KEY)
}

function clearAuth() {
  localStorage.removeItem(TOKEN_KEY)
  localStorage.removeItem(USER_KEY)
  sessionStorage.removeItem(TOKEN_KEY)
  sessionStorage.removeItem(USER_KEY)
}

export function useAuth() {
  const [authState, setAuthState] = useState('checking')
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(null)

  useEffect(() => {
    const storedToken = getStoredToken()
    const storedUser  = getStoredUser()

    if (!storedToken) { setAuthState('logged_out'); return }

    if (storedUser) {
      setUser(storedUser)
      setToken(storedToken)
      setAuthState('logged_in')
    }

    ;(async () => {
      try {
        const res = await fetch(`${BASE_URL}/auth/me?token=${encodeURIComponent(storedToken)}`)
        if (res.ok) {
          const data = await res.json()
          const freshUser = { userId: data.user_id, identifier: data.identifier, identifierType: data.identifier_type, name: data.name }
          setUser(freshUser)
          setToken(storedToken)
          setAuthState('logged_in')
          storeAuth(storedToken, freshUser, !!localStorage.getItem(TOKEN_KEY))
        } else {
          clearAuth(); setUser(null); setToken(null); setAuthState('logged_out')
        }
      } catch {
        if (!storedUser) setAuthState('logged_out')
      }
    })()
  }, []) // eslint-disable-line react-hooks/exhaustive-deps

  const login = useCallback((data) => {
    const userObj = { userId: data.user_id, identifier: data.identifier, identifierType: data.identifier_type, name: data.name || null }
    storeAuth(data.token, userObj, data.remember_me)
    setUser(userObj); setToken(data.token); setAuthState('logged_in')
  }, [])

  const logout = useCallback(async () => {
    const storedToken = getStoredToken()
    if (storedToken) {
      try { await fetch(`${BASE_URL}/auth/logout?token=${encodeURIComponent(storedToken)}`, { method: 'POST' }) } catch {}
    }
    clearAuth(); setUser(null); setToken(null); setAuthState('logged_out')
  }, [])

  const updateName = useCallback(async (name) => {
    if (!token || !name) return
    try {
      await fetch(`${BASE_URL}/auth/update-name?token=${encodeURIComponent(token)}&name=${encodeURIComponent(name)}`, { method: 'PATCH' })
      setUser(prev => {
        if (!prev) return prev
        const updated = { ...prev, name }
        storeAuth(token, updated, !!localStorage.getItem(TOKEN_KEY))
        return updated
      })
    } catch {}
  }, [token])

  return {
    authState,
    user,
    token,
    login,
    logout,
    updateName,
    isLoggedIn: authState === 'logged_in',
    isChecking: authState === 'checking',
  }
}
