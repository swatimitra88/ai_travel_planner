import React from 'react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import DestinationCard from './DestinationCard'
import TypingIndicator from './TypingIndicator'
import BookingConfirmCard from './BookingConfirmCard'

function formatInr(amount) {
  if (!amount) return 'N/A'
  if (amount >= 100000) return `₹${(amount / 100000).toFixed(1)}L`
  return `₹${amount.toLocaleString()}`
}

function BudgetPanel({ data }) {
  return (
    <div className="eligibility-panel" style={{ marginTop: 12 }}>
      <div className="eligibility-title">✈️ Estimated Budget Breakdown</div>
      <div className="eligibility-grid">
        {[
          ['Flights',       formatInr(data.flight_estimate)],
          ['Accommodation', formatInr(data.accommodation_estimate)],
          ['Food',          formatInr(data.food_estimate)],
          ['Activities',    formatInr(data.activities_estimate)],
          ['Misc / Buffer', formatInr(data.misc_estimate)],
          ['Per Person',    formatInr(data.budget_per_person)],
        ].map(([label, value]) => (
          <div key={label}>
            <div className="eligibility-item-label">{label}</div>
            <div className="eligibility-item-value">{value}</div>
          </div>
        ))}
      </div>
      <div style={{ marginTop: 8, fontSize: 11, color: data.is_feasible ? 'var(--success)' : 'var(--warning)' }}>
        {data.notes}
      </div>
    </div>
  )
}

function AtlasAvatar() {
  return (
    <div className="avatar aria-avatar" style={{ fontSize: 12, fontWeight: 800, color: '#fff' }}>✦</div>
  )
}

function UserAvatar({ userName }) {
  const initial = userName ? userName.charAt(0).toUpperCase() : 'U'
  return <div className="avatar user-avatar" title={userName || ''}>{initial}</div>
}

export default function MessageBubble({ message, onBookTrip, userName }) {
  const isUser = message.role === 'user'
  const isEmpty = !message.content && message.isStreaming

  return (
    <div className={`message-row fade-in ${isUser ? 'user-row' : ''}`}>
      {isUser ? <UserAvatar userName={userName} /> : <AtlasAvatar />}

      <div className="message-body">
        {!isUser && <div className="aria-name">Atlas ✦</div>}

        {isUser ? (
          <div className="user-message">{message.content}</div>
        ) : (
          <div className="aria-message">
            <div className="aria-bubble">
              {isEmpty ? (
                <TypingIndicator />
              ) : (
                <div className="message-content">
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>{message.content}</ReactMarkdown>
                </div>
              )}
              {message.isError && <div className="error-banner" style={{ marginTop: 8 }}>⚠ Error — please try again</div>}
              {message.tokenUsage && import.meta.env.DEV && (
                <div style={{ fontSize: 10, color: 'var(--text-muted)', marginTop: 6 }}>
                  {message.tokenUsage.input}↑ {message.tokenUsage.output}↓ tokens · ${message.tokenUsage.cost?.toFixed(5)}
                </div>
              )}
            </div>

            {message.budgetBreakdown && <BudgetPanel data={message.budgetBreakdown} />}

            {message.destinationCards && message.destinationCards.length > 0 && (
              <div className="property-cards-container">
                {message.destinationCards.map((card, i) => (
                  <DestinationCard key={card.id || i} card={card} onBookTrip={onBookTrip} />
                ))}
              </div>
            )}

            {message.bookingConfirm && <BookingConfirmCard booking={message.bookingConfirm} />}
          </div>
        )}
      </div>
    </div>
  )
}
