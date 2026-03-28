/**
 * useChat hook — manages Atlas conversation state.
 */
import { useState, useRef, useCallback, useEffect } from 'react'
import { streamMessage, getSession, getDestinationCards, createBooking } from '../services/api'

const SESSION_KEY_STORAGE = 'atlas_session_key'
const SESSION_HISTORY_KEY = 'atlas_session_history'
const USER_NAME_STORAGE   = 'atlas_user_name'
const MAX_HISTORY = 30

function generateMessageId() {
  return `msg_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`
}

function loadHistoryFromStorage() {
  try { return JSON.parse(localStorage.getItem(SESSION_HISTORY_KEY) || '[]') } catch { return [] }
}

function saveHistoryToStorage(history) {
  try { localStorage.setItem(SESSION_HISTORY_KEY, JSON.stringify(history.slice(-MAX_HISTORY))) } catch {}
}

function deriveTitleFromMessage(text) {
  if (!text) return 'Trip chat'
  const clean = text.replace(/[*_`#]/g, '').trim()
  return clean.length > 45 ? clean.slice(0, 42) + '…' : clean
}

const WELCOME = (id) => ({
  id: id || 'welcome',
  role: 'assistant',
  content: "Hey there! ✈️ I'm **Atlas**, your AI travel planner.\n\nI'll help you find the perfect destination, plan your itinerary, and figure out a realistic budget — no filler, just honest travel advice.\n\nMay I know your name before we start? 😊",
  timestamp: new Date(),
  destinationCards: [],
  quickReplies: []
})

export function useChat() {
  const [messages, setMessages] = useState([WELCOME(generateMessageId())])
  const [isStreaming, setIsStreaming] = useState(false)
  const [sessionKey, setSessionKey] = useState(() => sessionStorage.getItem(SESSION_KEY_STORAGE))
  const [quickReplies, setQuickReplies] = useState([])
  const [error, setError] = useState(null)
  const [sessionHistory, setSessionHistory] = useState(loadHistoryFromStorage)
  const [currentSessionTitle, setCurrentSessionTitle] = useState('')
  const [bookingModal, setBookingModal] = useState({ open: false, destinationId: null, destinationName: null })
  const [userName, setUserName] = useState(() => sessionStorage.getItem(USER_NAME_STORAGE) || '')
  const streamingMsgId = useRef(null)
  const firstUserMsg = useRef(null)
  const didAutoLoad = useRef(false)

  // Restore session on startup
  useEffect(() => {
    const storedKey = sessionStorage.getItem(SESSION_KEY_STORAGE)
    if (storedKey && !didAutoLoad.current) {
      didAutoLoad.current = true
      ;(async () => {
        try {
          const data = await getSession(storedKey)
          const rawHistory = data?.history || []
          if (rawHistory.length === 0) return

          const allDestIds = []
          for (const msg of rawHistory) {
            for (const id of (msg.metadata?.destination_ids || [])) {
              if (!allDestIds.includes(id)) allDestIds.push(id)
            }
          }
          const allCards = await getDestinationCards(allDestIds)
          const cardsById = {}
          for (const card of allCards) cardsById[card.id] = card

          const restored = rawHistory.map((msg) => ({
            id: generateMessageId(),
            role: msg.role,
            content: msg.content,
            timestamp: new Date(),
            destinationCards: (msg.metadata?.destination_ids || []).map(id => cardsById[id]).filter(Boolean),
            quickReplies: msg.metadata?.quick_replies || [],
            isStreaming: false,
            ...(msg.metadata?.cost_usd != null ? { tokenUsage: { input: msg.metadata.input_tokens, output: msg.metadata.output_tokens, cost: msg.metadata.cost_usd } } : {})
          }))

          const lastAssistant = [...restored].reverse().find(m => m.role === 'assistant')
          if (lastAssistant?.quickReplies?.length) setQuickReplies(lastAssistant.quickReplies)
          if (data.context?.user_name) {
            setUserName(data.context.user_name)
            sessionStorage.setItem(USER_NAME_STORAGE, data.context.user_name)
          }
          setMessages(restored)
          const found = loadHistoryFromStorage().find(s => s.sessionKey === storedKey)
          setCurrentSessionTitle(found?.title || '')
          firstUserMsg.current = found?.title || null
        } catch (err) {
          console.error('[Atlas] Auto-load session failed:', err)
        }
      })()
    }
  }, []) // eslint-disable-line react-hooks/exhaustive-deps

  const upsertSessionHistory = useCallback((key, title) => {
    setSessionHistory(prev => {
      const existing = prev.find(s => s.sessionKey === key)
      const updated = existing
        ? prev.map(s => s.sessionKey === key ? { ...s, title: title || s.title } : s)
        : [{ sessionKey: key, title: title || 'Trip chat', timestamp: new Date().toISOString() }, ...prev]
      saveHistoryToStorage(updated)
      return updated
    })
  }, [])

  const sendMessage = useCallback(async (userMessage) => {
    if (!userMessage.trim() || isStreaming) return
    setError(null)
    setQuickReplies([])

    if (!firstUserMsg.current) {
      firstUserMsg.current = userMessage
      setCurrentSessionTitle(deriveTitleFromMessage(userMessage))
    }

    const userMsgId = generateMessageId()
    setMessages(prev => [...prev, { id: userMsgId, role: 'user', content: userMessage, timestamp: new Date() }])

    const assistantMsgId = generateMessageId()
    streamingMsgId.current = assistantMsgId
    setMessages(prev => [...prev, { id: assistantMsgId, role: 'assistant', content: '', timestamp: new Date(), isStreaming: true, destinationCards: [], quickReplies: [] }])

    setIsStreaming(true)
    let accumulatedText = ''

    await streamMessage(userMessage, sessionKey, {
      onSessionInit: (data) => {
        const key = data.session_key
        setSessionKey(key)
        sessionStorage.setItem(SESSION_KEY_STORAGE, key)
        upsertSessionHistory(key, deriveTitleFromMessage(firstUserMsg.current || userMessage))
        if (data.user_name) {
          setUserName(data.user_name)
          sessionStorage.setItem(USER_NAME_STORAGE, data.user_name)
        }
      },
      onText: (token) => {
        accumulatedText += token
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, content: accumulatedText, isStreaming: true } : msg))
      },
      onDestinationCards: (cards) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, destinationCards: cards || [] } : msg))
      },
      onQuickReplies: (options) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, quickReplies: options || [] } : msg))
        setQuickReplies(options || [])
      },
      onBudgetBreakdown: (data) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, budgetBreakdown: data } : msg))
      },
      onTripBooking: (data) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, tripBooking: data } : msg))
        setBookingModal({ open: true, destinationId: data.destination_id, destinationName: data.destination_name })
      },
      onDone: (data) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId
          ? { ...msg, content: data.full_text || accumulatedText, isStreaming: false, tokenUsage: { input: data.input_tokens, output: data.output_tokens, cost: data.cost_usd } }
          : msg))
        setIsStreaming(false)
        streamingMsgId.current = null
      },
      onError: (errMsg) => {
        setMessages(prev => prev.map(msg => msg.id === assistantMsgId ? { ...msg, content: errMsg, isStreaming: false, isError: true } : msg))
        setIsStreaming(false)
        setError(errMsg)
        streamingMsgId.current = null
      }
    })
  }, [isStreaming, sessionKey, upsertSessionHistory])

  const handleQuickReply = useCallback((option) => { setQuickReplies([]); sendMessage(option) }, [sendMessage])

  const clearChat = useCallback(() => {
    setMessages([WELCOME(generateMessageId())])
    setSessionKey(null)
    setQuickReplies([])
    setUserName('')
    setError(null)
    setCurrentSessionTitle('')
    firstUserMsg.current = null
    sessionStorage.removeItem(SESSION_KEY_STORAGE)
    sessionStorage.removeItem(USER_NAME_STORAGE)
  }, [])

  const openBookingModal = useCallback((destinationId, destinationName) => {
    setBookingModal({ open: true, destinationId, destinationName })
  }, [])

  const closeBookingModal = useCallback(() => {
    setBookingModal({ open: false, destinationId: null, destinationName: null })
  }, [])

  const submitBooking = useCallback(async (formData) => {
    try {
      const booking = await createBooking({ session_key: sessionKey || 'guest', ...formData })
      setMessages(prev => [...prev, {
        id: generateMessageId(),
        role: 'assistant',
        content: `Your trip enquiry for **${formData.destination_name}** is confirmed! We'll contact you at **${formData.phone}** to finalise the details. Exciting times ahead! 🎉`,
        timestamp: new Date(),
        destinationCards: [],
        quickReplies: [],
        bookingConfirm: booking,
        isStreaming: false,
      }])
      closeBookingModal()
    } catch (err) {
      console.error('[Atlas] Booking failed:', err)
      throw err
    }
  }, [sessionKey, closeBookingModal])

  const loadSession = useCallback(async (key) => {
    if (key === sessionKey && messages.some(m => m.role === 'user')) return
    setError(null); setQuickReplies([])
    setSessionKey(key)
    sessionStorage.setItem(SESSION_KEY_STORAGE, key)

    const loadingId = generateMessageId()
    setMessages([{ id: loadingId, role: 'assistant', content: '', timestamp: new Date(), isStreaming: true, destinationCards: [], quickReplies: [] }])

    try {
      const data = await getSession(key)
      const rawHistory = data?.history || []
      if (rawHistory.length === 0) { setMessages([WELCOME(generateMessageId())]); return }

      const allDestIds = []
      for (const msg of rawHistory) {
        for (const id of (msg.metadata?.destination_ids || [])) {
          if (!allDestIds.includes(id)) allDestIds.push(id)
        }
      }
      const allCards = await getDestinationCards(allDestIds)
      const cardsById = {}
      for (const card of allCards) cardsById[card.id] = card

      const restored = rawHistory.map((msg) => ({
        id: generateMessageId(),
        role: msg.role,
        content: msg.content,
        timestamp: new Date(),
        destinationCards: (msg.metadata?.destination_ids || []).map(id => cardsById[id]).filter(Boolean),
        quickReplies: msg.metadata?.quick_replies || [],
        isStreaming: false,
        ...(msg.metadata?.cost_usd != null ? { tokenUsage: { input: msg.metadata.input_tokens, output: msg.metadata.output_tokens, cost: msg.metadata.cost_usd } } : {})
      }))

      const lastAssistant = [...restored].reverse().find(m => m.role === 'assistant')
      if (lastAssistant?.quickReplies?.length) setQuickReplies(lastAssistant.quickReplies)
      if (data.context?.user_name) {
        setUserName(data.context.user_name)
        sessionStorage.setItem(USER_NAME_STORAGE, data.context.user_name)
      }
      setMessages(restored)
    } catch (err) {
      console.error('[Atlas] Failed to load session:', err)
      setMessages([{ id: generateMessageId(), role: 'assistant', content: "Couldn't load this conversation. Start chatting and I'll pick up from context.", timestamp: new Date(), destinationCards: [], quickReplies: [] }])
    }

    const found = loadHistoryFromStorage().find(s => s.sessionKey === key)
    setCurrentSessionTitle(found?.title || '')
    firstUserMsg.current = found?.title || null
  }, [sessionKey, messages])

  return { messages, isStreaming, quickReplies, error, sessionKey, sessionHistory, currentSessionTitle, bookingModal, userName, sendMessage, handleQuickReply, clearChat, loadSession, openBookingModal, closeBookingModal, submitBooking }
}
