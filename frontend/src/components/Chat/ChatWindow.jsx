import React, { useEffect, useRef } from 'react'
import MessageBubble from './MessageBubble'
import QuickReplies from './QuickReplies'
import ChatInput from './ChatInput'

function AtlasAvatar() {
  return (
    <div className="aria-avatar" style={{ flexShrink: 0, marginTop: 2, width: 32, height: 32, borderRadius: 8, background: 'linear-gradient(135deg, #0e7490, #164e63)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 14, color: '#fff' }}>
      ✦
    </div>
  )
}

function WelcomeState({ onSend, userName }) {
  const suggestions = [
    'Beach holiday in Southeast Asia under ₹1L',
    'Honeymoon destinations in Europe',
    '10-day solo trip to Vietnam or Sri Lanka',
    'Family trip to Rajasthan in December',
  ]

  const greeting = userName
    ? `Welcome back, ${userName}! 😊 Where are we heading next?`
    : `Hi there! ✈️ I'm Atlas — your honest AI travel guide. Before we dive in, may I know your name?`

  return (
    <div className="welcome-state">
      <div className="welcome-aria-bubble">
        <AtlasAvatar />
        <div className="welcome-aria-message">
          <div className="aria-name">Atlas ✦</div>
          <div className="welcome-aria-text">{greeting}</div>
        </div>
      </div>
      <div className="welcome-suggestions-label">{userName ? 'Jump back in:' : 'Or try a quick start:'}</div>
      <div className="welcome-suggestions">
        {suggestions.map((s, i) => (
          <button key={i} className="suggestion-chip" onClick={() => onSend(s)}>{s}</button>
        ))}
      </div>
    </div>
  )
}

export default function ChatWindow({ messages, isStreaming, quickReplies, onSend, onQuickReply, onBookTrip, userName }) {
  const messagesEndRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const hasUserMessages = messages.some(m => m.role === 'user')

  return (
    <div className="chat-window">
      <div className="messages-area">
        {!hasUserMessages ? (
          <WelcomeState onSend={onSend} userName={userName} />
        ) : (
          <div className="messages-inner">
            {messages.map((msg) => (
              <MessageBubble key={msg.id} message={msg} onBookTrip={onBookTrip} userName={userName} />
            ))}
            {quickReplies.length > 0 && (
              <QuickReplies options={quickReplies} onSelect={onQuickReply} disabled={isStreaming} />
            )}
            <div ref={messagesEndRef} />
          </div>
        )}
      </div>
      <ChatInput onSend={onSend} disabled={isStreaming} />
    </div>
  )
}
