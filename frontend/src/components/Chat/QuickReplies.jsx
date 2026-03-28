import React from 'react'

export default function QuickReplies({ options, onSelect, disabled }) {
  if (!options || options.length === 0) return null
  return (
    <div className="quick-replies">
      {options.map((option, i) => (
        <button
          key={i}
          onClick={() => !disabled && onSelect(option)}
          disabled={disabled}
          className="quick-reply-btn"
          style={disabled ? { opacity: 0.4, cursor: 'not-allowed' } : {}}
        >
          {option}
        </button>
      ))}
    </div>
  )
}
