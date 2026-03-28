import React, { useState, useCallback, useEffect } from 'react'
import ChatWindow from './components/Chat/ChatWindow'
import TripModal from './components/Chat/TripModal'
import LoginScreen from './components/Auth/LoginScreen'
import { useChat } from './hooks/useChat'
import { useAuth } from './hooks/useAuth'
import { Plus, MessageSquare, Sparkles, LogOut } from 'lucide-react'

function AtlasLogo({ size = 28 }) {
  return (
    <div style={{
      width: size, height: size, borderRadius: Math.round(size * 0.25),
      background: 'linear-gradient(135deg, #0e7490, #164e63)',
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontSize: Math.round(size * 0.5), color: '#fff', flexShrink: 0,
      boxShadow: '0 2px 8px rgba(14,116,144,0.35)'
    }}>
      ✦
    </div>
  )
}

function groupSessionsByDate(sessions) {
  const now = new Date()
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate())
  const yesterday = new Date(today); yesterday.setDate(yesterday.getDate() - 1)
  const lastWeek = new Date(today); lastWeek.setDate(lastWeek.getDate() - 7)

  const groups = { Today: [], Yesterday: [], 'Last 7 days': [], Older: [] }
  sessions.forEach(s => {
    const d = new Date(s.timestamp)
    if (d >= today) groups['Today'].push(s)
    else if (d >= yesterday) groups['Yesterday'].push(s)
    else if (d >= lastWeek) groups['Last 7 days'].push(s)
    else groups['Older'].push(s)
  })
  return groups
}

export default function App() {
  const { authState, user, token, login, logout, updateName, isLoggedIn, isChecking } = useAuth()

  const {
    messages, isStreaming, quickReplies, error, sendMessage, handleQuickReply,
    clearChat, sessionKey, sessionHistory, loadSession, currentSessionTitle,
    bookingModal, userName, openBookingModal, closeBookingModal, submitBooking,
  } = useChat()

  useEffect(() => {
    if (isLoggedIn && userName && user && !user.name && userName !== user.name) {
      updateName(userName)
    }
  }, [userName, isLoggedIn, user, updateName])

  const groups = groupSessionsByDate(sessionHistory)

  if (isChecking) {
    return (
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100vh', background: 'var(--bg-app)' }}>
        <div style={{ textAlign: 'center', color: 'var(--text-muted)', fontSize: 14 }}>
          <div style={{ marginBottom: 12, fontSize: 28 }}>✦</div>
          Loading Atlas…
        </div>
      </div>
    )
  }

  if (!isLoggedIn) return <LoginScreen onLogin={login} />

  return (
    <div style={{ display: 'flex', width: '100%', height: '100vh', overflow: 'hidden', background: 'var(--bg-app)' }}>

      {/* ── Sidebar ── */}
      <aside className="sidebar">
        <div className="sidebar-header">
          <div className="sidebar-logo">
            <AtlasLogo size={34} />
            <div>
              <div className="logo-text">Atlas <span>· AI Travel</span></div>
              <div style={{ fontSize: '10px', color: 'var(--text-muted)', marginTop: 1 }}>AI Travel Planner</div>
            </div>
          </div>
          <button className="new-chat-btn" onClick={clearChat}>
            <Plus size={15} />
            New trip chat
          </button>
        </div>

        <div className="sidebar-history">
          {sessionHistory.length === 0 ? (
            <div style={{ padding: '16px 8px', textAlign: 'center', color: 'var(--text-muted)', fontSize: 12 }}>
              Your trip chats will appear here
            </div>
          ) : (
            Object.entries(groups).map(([label, items]) =>
              items.length > 0 ? (
                <div key={label}>
                  <div className="history-group-label">{label}</div>
                  {items.map(s => (
                    <div
                      key={s.sessionKey}
                      className={`session-item ${s.sessionKey === sessionKey ? 'active' : ''}`}
                      onClick={() => loadSession(s.sessionKey)}
                      title={s.title}
                    >
                      <MessageSquare size={13} style={{ flexShrink: 0, opacity: 0.6 }} />
                      <span className="session-item-title">{s.title || 'Trip chat'}</span>
                      <div className="session-item-dot" />
                    </div>
                  ))}
                </div>
              ) : null
            )
          )}
        </div>

        <div className="sidebar-footer">
          <div className="sidebar-user-card">
            <div className="sidebar-user-avatar">
              {(user?.name || user?.identifier || 'U').charAt(0).toUpperCase()}
            </div>
            <div className="sidebar-user-info">
              <div className="sidebar-user-name">{user?.name || 'Traveler'}</div>
              <div className="sidebar-user-id">{user?.identifier}</div>
            </div>
          </div>
          <button className="sidebar-signout-btn" onClick={logout}>
            <LogOut size={14} />
            Sign out
          </button>
          <div className="sidebar-tagline">
            <Sparkles size={10} color="var(--cyan-400)" />
            Worldwide · 500+ destinations
          </div>
        </div>
      </aside>

      {/* ── Main ── */}
      <main className="main-area">
        <div className="main-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, flex: 1 }}>
            <AtlasLogo size={22} />
            <span className="main-header-title">
              {currentSessionTitle || 'Atlas · AI Travel Planner'}
            </span>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <div className={`main-header-badge${isStreaming ? ' thinking' : ''}`}>
              {isStreaming ? '● Planning…' : '● Online'}
            </div>
          </div>
        </div>

        {error && (
          <div style={{ padding: '0 24px', paddingTop: 12 }}>
            <div className="error-banner">⚠ {error}</div>
          </div>
        )}

        <ChatWindow
          messages={messages}
          isStreaming={isStreaming}
          quickReplies={quickReplies}
          onSend={sendMessage}
          onQuickReply={handleQuickReply}
          onBookTrip={openBookingModal}
          userName={userName || user?.name || ''}
        />
      </main>

      {/* Trip Modal */}
      {bookingModal.open && (
        <TripModal
          destinationId={bookingModal.destinationId}
          destinationName={bookingModal.destinationName}
          sessionKey={sessionKey}
          onSubmit={submitBooking}
          onClose={closeBookingModal}
        />
      )}
    </div>
  )
}
