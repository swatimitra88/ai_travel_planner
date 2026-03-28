/**
 * API service for Atlas backend communication.
 */

const BASE_URL = '/api/v1'

export async function streamMessage(message, sessionId, callbacks) {
  const {
    onText, onDestinationCards, onQuickReplies, onBudgetBreakdown,
    onTripBooking, onSessionInit, onDone, onError
  } = callbacks

  try {
    const response = await fetch(`${BASE_URL}/chat/message`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, session_id: sessionId }),
    })

    if (!response.ok) throw new Error(`HTTP ${response.status}: ${response.statusText}`)

    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''

    while (true) {
      const { done, value } = await reader.read()
      if (done) break

      buffer += decoder.decode(value, { stream: true })
      const parts = buffer.split('\n\n')
      buffer = parts.pop() ?? ''

      for (const part of parts) {
        const line = part.trim()
        if (!line.startsWith('data: ')) continue

        try {
          const json = JSON.parse(line.slice(6))
          const { event, data } = json

          switch (event) {
            case 'session_init':   onSessionInit?.(data); break
            case 'text':           onText?.(data.text); break
            case 'destination_cards': onDestinationCards?.(data.cards); break
            case 'quick_replies':  onQuickReplies?.(data.options); break
            case 'budget_breakdown': onBudgetBreakdown?.(data); break
            case 'trip_booking':   onTripBooking?.(data); break
            case 'done':           onDone?.(data); break
            case 'error':          onError?.(data.message || 'Something went wrong'); break
            default:               console.warn('[Atlas] Unknown SSE event:', event)
          }
        } catch (parseErr) {
          console.error('[Atlas] Failed to parse SSE event:', parseErr, line)
        }
      }
    }
  } catch (err) {
    console.error('[Atlas] Stream error:', err)
    onError?.(err.message || 'Connection error. Please try again.')
  }
}

export async function createBooking(payload) {
  const res = await fetch(`${BASE_URL}/bookings/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  })
  if (!res.ok) throw new Error('Booking failed')
  return res.json()
}

export async function getSession(sessionKey) {
  const res = await fetch(`${BASE_URL}/chat/session/${sessionKey}`)
  if (!res.ok) return null
  return res.json()
}

export async function getDestinationCards(destinationIds) {
  if (!destinationIds || destinationIds.length === 0) return []
  const res = await fetch(`${BASE_URL}/destinations/batch`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ ids: destinationIds }),
  })
  if (!res.ok) return []
  const data = await res.json()
  return data.cards || []
}

export async function clearSession(sessionKey) {
  await fetch(`${BASE_URL}/chat/session/${sessionKey}`, { method: 'DELETE' })
}
