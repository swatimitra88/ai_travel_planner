import React from 'react'
import { CheckCircle } from 'lucide-react'

export default function BookingConfirmCard({ booking }) {
  if (!booking) return null
  return (
    <div style={{
      marginTop: 12, padding: '12px 16px', background: 'rgba(22,163,74,0.07)',
      border: '1px solid rgba(22,163,74,0.2)', borderRadius: 10,
      display: 'flex', alignItems: 'flex-start', gap: 10
    }}>
      <CheckCircle size={18} color="#16a34a" style={{ flexShrink: 0, marginTop: 1 }} />
      <div>
        <div style={{ fontSize: 13, fontWeight: 700, color: '#16a34a', marginBottom: 2 }}>
          Trip enquiry received!
        </div>
        <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
          {booking.destination_name} · Booking #{String(booking.booking_id || '').slice(0, 8).toUpperCase()}
        </div>
        <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 4 }}>
          {booking.message || "Our team will contact you to confirm the details."}
        </div>
      </div>
    </div>
  )
}
